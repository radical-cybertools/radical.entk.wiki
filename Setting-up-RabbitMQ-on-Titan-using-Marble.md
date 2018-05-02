# Setting up RabbitMQ on Titan using Marble

## Connecting to the Openshift web UI

* Setup the SOCKS proxy by running ```ssh -D 8080 <username>@dtn.ccs.ornl.gov``` on your terminal
* In your browser, go into proxy settings and enter SOCKS host as ```localhost``` and port as ```8080```
* Open ``https://marble.ccs.ornl.gov:8443`` in your browser and login using ORNL credentials


Follow documentation at https://doc.marble.ccs.ornl.gov to setup a deployment
and a service. 

## Setting up deployment: https://doc.marble.ccs.ornl.gov/containers/deploy.html

## Setting up container pod (skip if deployment is setup)
* Select ``Applications>Pod`` from the left sidebar
* Select ``Project>Import YAML`` from the top-right button.
* Insert following YAML file:
```
apiVersion: v1
kind: Pod
metadata:
  name: radical-entk-rmq-pod
  labels:
    app: radical-entk-rmq
spec:
  containers:
  - name: rmq
    image: "rabbitmq:3.7.3"
    imagePullPolicy: Always
    ports:
    - containerPort: 4369
      protocol: TCP
      name: tcp-4369
    - containerPort: 5671
      protocol: TCP
      name: tcp-5671
    - containerPort: 5672
      protocol: TCP
      name: tcp-5672
    - containerPort: 25672
      protocol: TCP
      name: tcp-25672
```

## Setting up container service
* Select ``Applications>Service`` from the left sidebar
* Select ``Project>Import YAML`` from the top-right button.
* Insert following YAML file:
```
apiVersion: v1
kind: Service
metadata: 
  name: radical-entk-rmq-service
spec:
  type: NodePort
  selector:
    app: radical-entk-rmq
  ports:
  - port: 4369
    nodePort: 30369
    name: tcp-4369
  - port: 5671
    nodePort: 30671
    name: tcp-5671
  - port: 5672
    nodePort: 30672
    name: tcp-5672
  - port: 25672
    nodePort: 31672
    name: tcp-25672
```

## Additional notes
* Size of the container can be increased by editing the pod yaml file. Once a pod is created, openshift
adds some more keys to the yaml file. These keys can then be edited to provision more resources to the 
container.