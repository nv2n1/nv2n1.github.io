---
title: "mosquitto(7)"
name: "mosquitto"
section: "7"
letter: "m"
url: "/docs/linux/man/7-mosquitto/"
description: "mosquitto – Project overview"
---

<p>mosquitto – Project overview</p> <h2>DESCRIPTION</h2>
<p>The mosquitto project contains MQTT related programs, and comprises the mosquitto broker and applications, command line clients, and a client library for implementing custom MQTT clients. A brief description of some MQTT features is available at <b><a href="/docs/linux/man/7-mqtt/">mqtt</a></b>(7).</p>
<p>Mosquitto is an <b>Eclipse Foundation project</b>, part of the <b>IoT top level project</b>.</p>
<p>The project home page is at <b>mosquitto.org</b>, the github project is at <b>github.com/eclipse-mosquitto/mosquitto</b>, and the project provides a public MQTT test broker available at <b>test.mosquitto.org</b>.</p>
<p>Development is driven by <b>Cedalo</b>, who also provide professional support and enterprise features for mosquitto.</p> <h2>MOSQUITTO BROKER</h2>
<p>The mosquitto broker is the core of the project. Details on starting the broker, MQTT support, and feature descriptions can be found in <b><a href="/docs/linux/man/8-mosquitto/">mosquitto</a></b>(8). A full description of the configuration file format can be found in <b><a href="/docs/linux/man/5-mosquitto-conf/">mosquitto.conf</a></b>(5).</p> <h2>MOSQUITTO BROKER APPLICATIONS</h2>
<p>These command line applications directly support the running of the mosquitto broker.</p> <h3>mosquitto_ctrl</h3>
<p>This can be used to interact with the broker MQTT APIs when the broker is running. It can run in batch mode, where all arguments are provided on the command line, or from version 2.1 onwards, in an interactive shell mode.</p>
<p>The batch mode is described in <b><a href="/docs/linux/man/1-mosquitto_ctrl/">mosquitto_ctrl</a></b>(1), with the Dynamic Security module described in <b><a href="/docs/linux/man/1-mosquitto_ctrl_dynsec/">mosquitto_ctrl_dynsec</a></b>(1).</p>
<p>The interactive shell mode is described in <b><a href="/docs/linux/man/1-mosquitto_ctrl_shell/">mosquitto_ctrl_shell</a></b>(1).</p> <h3>mosquitto_passwd</h3>
<p>This tool is used to generate and modify password files that can be used with the <b>mosquitto_password_file</b> plugin or <b>password_file</b> configuration option. It is described in <b><a href="/docs/linux/man/1-mosquitto_passwd/">mosquitto_passwd</a></b>(1).</p> <h3>mosquitto_signal</h3>
<p>Available from version 2.1.</p>
<p>This tool is used to send signals to the broker. On POSIX systems it performs the same task as the <b>kill</b> command, but with named signals. On Windows it is the only method of sending signals to the broker. It is described in <b><a href="/docs/linux/man/1-mosquitto_signal/">mosquitto_signal</a></b>(1).</p> <h2>MOSQUITTO MQTT COMMAND LINE CLIENTS</h2>
<p>These command line tools act as MQTT clients and can be useful for testing and automation of tasks related to any MQTT broker.</p> <h3>mosquitto_pub</h3>
<p>This client can publish messages to a broker. It supports sending simple messages from the command line, reading from stdin, and sending files. It is described at <b><a href="/docs/linux/man/1-mosquitto_pub/">mosquitto_pub</a></b>(1).</p> <h3>mosquitto_rr</h3>
<p>This client operates in a request/response style by sending a single message to a broker and waiting for a response on another topic. Request/response support is an MQTT v5.0 feature, but it is not required most cases for this client. It is described at <b><a href="/docs/linux/man/1-mosquitto_rr/">mosquitto_rr</a></b>(1).</p> <h3>mosquitto_sub</h3>
<p>This client subscribes to topics on the broker and prints messages that it receives. It has a wide variety of output options. It is described at <b><a href="/docs/linux/man/1-mosquitto_sub/">mosquitto_sub</a></b>(1).</p> <h2>MOSQUITTO CLIENT LIBRARY</h2>
<p>The Mosquitto client library is described at <b><a href="/docs/linux/man/3-libmosquitto/">libmosquitto</a></b>(3).</p> <h2>AUTHOR</h2>
<p>Roger Light &lt;roger@atchoo.org&gt;</p>
