class Laptop:
    brand = "Acer"
    cost = 45000

    def getdetails(self, model, Ram, SSD, processor):
        self.model = model
        self.Ram = Ram
        self.SSD = SSD
        self.processor = processor

    def printd(self):
        print("Model:", self.model)
        print("RAM:", self.Ram)
        print("SSD:", self.SSD)
        print("Processor:", self.processor)

lap = Laptop()
lap.getdetails("Acer Aspire 7", "8GB", "512GB", "Intel")
lap.printd()
