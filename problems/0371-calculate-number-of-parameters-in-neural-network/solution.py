def calculate_parameters(layers: list[dict]) -> int:
    # Your code here
    trainable_parameters = 0

    for layer in layers:
        if layer['type'] == 'dense':
            trainable_parameters += layer['input_size'] * layer['output_size']
            if layer.get('bias', True):
                trainable_parameters += layer['output_size']

        else:
            in_trainable_peram = 0
            in_trainable_peram += (layer['in_channels']*(layer['kernel_size']**2))
            if layer.get('bias', True):
                in_trainable_peram += 1
            trainable_parameters += in_trainable_peram * layer['out_channels']


        

    return trainable_parameters