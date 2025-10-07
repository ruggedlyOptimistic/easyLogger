import os

class Logger:

    def __init__(self, filename, dir='logs'):
        self.filename = filename
        
        try:
            self.log_path = os.path.join(os.getcwd(), dir, filename)
        except Exception as e:
            print(f"Fatal exception during log path creation! -> {e}")

        self.log_targets = ['console', 'file', 'all']

    def log(self, msg: str, target='all'):
        
        if target in self.log_targets:
            if target == 'console' or target == 'all':
                print(msg)
            if target == 'file' or target == 'all':
                try:
                    with open(self.log_path, '+a') as f:
                        f.write(msg+'\n')
                    f.close()
                
                except Exception as e:
                    print(f"Fatal exception encountered! -> {e}")

        else:
            print("The specified log target is unsupported!")


if __name__ == '__main__':
    logger = Logger('test_log')

    logger.log("this is a test!")
    logger.log("...of the append mode :)")
    logger.log("you shouldn't see me in the file", 'console')
    logger.log("test complete.")
