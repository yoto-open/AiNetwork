
ClientIdNeuronLayerHeightMap = {} #{{0,0,"cli0"}}
Layer0Size = 0


def sendSignalToClient(signal):
    return

def parsePromptIntoLayerZero(prompt):
    return

def promptIn(prompt):
    if promptToBig(prompt):
        return
    if promtNotSecure(prompt):
        return
    else:
        Layer0 = parsePromptIntoLayerZero(prompt)
        return

def promptToBig(prompt):
    if len(prompt) > Layer0Size :
        return True
    else:
        return False

def promtNotSecure(prompt):
    return False

def gotFeedback(Boolean):
    return

def startForwardPropagation():
    return

def startBackwardCorrection(correctionPercent):
    return
