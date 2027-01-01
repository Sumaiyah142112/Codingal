#The population of interest is 10,000 Australian Shepherd puppies. Let's see what proportion of Aussie dogs have blue eyes and what proportion is hazel (assuming these are the only two eye colours they can have which is not true in reality!). Let’s assume I was able to find 20 puppies to participate in an experiment as our sample. The blue-eyed proportion (proportion is the mean of 0, 1 values) in those 30 puppies is our statistic. Simulate the sample and explain what you understand from it. Here is the sample - [1,0,1,1,1,1,0,0,0,0,1,1,1,1,1,1,1,1,1,1] Here 1 represents the puppies with blue eyes, and 0 represents the puppies with hazel eyes.

import numpy as np
import matplotlib.pyplot as plt
np.random.seed(42)

puppies = np.array([1,0,1,1,1,1,0,0,0,0,1,1,1,1,1,1,1,1,1,1])

p = puppies.mean()
print('Mean: ',p)
print('Standard Deviation: ',p.std())
print('Variance: ',p.var())
np.random.choice(puppies,size= (1,5),replace = True)
np.random.choice(puppies,size= (1,5),replace = True).mean()

print('\nSampling distribution with size 5\n')
sample_props = []
for i in range(10000):
    sample = np.random.choice(puppies,5,replace=True)
    sample_props.append(sample.mean())
sample_props = np.array(sample_props)

sm = sample_props.mean()
print('Mean: ',sm)
print('Standard Deviation: ',sample_props.std())
print('Variance: ',sample_props.var())

print('\nSampling distribution with size 20\n')
twenty_sample_props = []
for i in range(10000):
    sample = np.random.choice(puppies,20,replace=True)
    twenty_sample_props.append(sample.mean())
twenty_sample_props= np.array(sample_props)

print('New Mean: ',twenty_sample_props.mean())
print('New Standard Deviation: ',twenty_sample_props.std())
print('New Variance: ',twenty_sample_props.var())


#
sample_size = [1,10,50,100]
means = []
np.random.seed(1)

for j in sample_size:
    sample_means = []
    for i in range(1000):
        samples = np.random.randint(-40,40,j)
        sample_mean = np.mean(samples)
        sample_means.append(sample_mean)
    means.append(sample_means)

fig , ax = plt.subplots(2,2,figsize = (10,8))
k = 0
for i in range(2):
    for j in range(2):
        ax[i,j].hist(means[k],bins = 10,density = True)
        ax[i,j].set_title('Sample Size: ' + str(sample_size[k]))
        k+= 1

plt.tight_layout()
plt.show()

