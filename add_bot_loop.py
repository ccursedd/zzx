#!/usr/bin/env python3

with open('main.py', 'r') as f:
    content = f.read()

# Check if _bot_loop already exists
if '_bot_loop' not in content:
    print("Adding _bot_loop function...")
    
    # Find where to insert _bot_loop (before _ping_bots_loop)
    bot_loop = '''
    def _bot_loop(self, client, username):
        """Keep bot connection alive"""
        try:
            while True:
                client.settimeout(60)
                try:
                    data = client.recv(1024)
                    if not data:
                        break
                except socket.timeout:
                    # Send keep-alive PING
                    try:
                        client.send(b'PING\\n')
                    except:
                        break
                    continue
                except:
                    break
        except:
            pass
        finally:
            self.bot_manager.remove(client)
            try:
                client.close()
            except:
                pass
'''
    
    # Insert before _ping_bots_loop
    content = content.replace('    def _ping_bots_loop(self):', bot_loop + '\n    def _ping_bots_loop(self):')
    
    # Also fix the bot authentication to use _bot_loop
    old_auth = '''if verify_bot_auth(password, username, self.bot_secret):
                self.bot_manager.register(client, address, username)
                return'''
    new_auth = '''if verify_bot_auth(password, username, self.bot_secret):
                self.bot_manager.register(client, address, username)
                threading.Thread(target=self._bot_loop, args=(client, username), daemon=True).start()
                return'''
    content = content.replace(old_auth, new_auth)
    
    with open('main.py', 'w') as f:
        f.write(content)
    print("✅ _bot_loop added successfully!")
else:
    print("_bot_loop already exists")

