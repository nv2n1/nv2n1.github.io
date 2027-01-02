---
title: "remote-gpio(7)"
name: "remote-gpio"
section: "7"
letter: "r"
url: "/docs/linux/man/7-remote-gpio/"
description: "remote-gpio – GPIO Zero remote GPIO guide"
---

<p>remote-gpio – GPIO Zero remote GPIO guide</p>
<p>GPIO Zero supports a number of different pin implementations (low-level pin libraries which deal with the GPIO pins directly). By default, the RPi.GPIO &lt;https://pypi.python.org/pypi/RPi.GPIO&gt; library is used (assuming it is installed on your system), but you can optionally specify one to use. For more information, see the API - Pins documentation page.</p>
<p>One of the pin libraries supported, pigpio &lt;http://abyz.me.uk/rpi/pigpio/python.html&gt;, provides the ability to control GPIO pins remotely over the network, which means you can use GPIO Zero to control devices connected to a Raspberry Pi on the network. You can do this from another Raspberry Pi, or even from a PC.</p>
<p>See the Remote GPIO Recipes page for examples on how remote pins can be used.</p> <h2>PREPARING THE RASPBERRY PI</h2>
<p>If you're using Raspberry Pi OS (desktop - not Lite) then you have everything you need to use the remote GPIO feature. If you're using Raspberry Pi OS Lite, or another distribution, you'll need to install pigpio:</p> 
<pre>$ sudo apt install pigpio
</pre>
<p>Alternatively, pigpio is available from abyz.me.uk &lt;http://abyz.me.uk/rpi/pigpio/download.html&gt;.</p>
<p>You'll need to enable remote connections, and launch the pigpio daemon on the Raspberry Pi.</p> <h3>Enable remote connections</h3>
<p>On the Raspberry Pi OS desktop image, you can enable <i>Remote GPIO</i> in the Raspberry Pi configuration tool: [image]</p>
<p>Alternatively, enter <b>sudo raspi-config</b> on the command line, and enable Remote GPIO. This is functionally equivalent to the desktop method.</p>
<p>This will allow remote connections (until disabled) when the pigpio daemon is launched using <b>systemctl</b> (see below). It will also launch the pigpio daemon for the current session. Therefore, nothing further is required for the current session, but after a reboot, a <b>systemctl</b> command will be required.</p> <h3>Command-line: systemctl</h3>
<p>To automate running the daemon at boot time, run:</p> 
<pre>$ sudo systemctl enable pigpiod
</pre>
<p>To run the daemon once using <b>systemctl</b>, run:</p> 
<pre>$ sudo systemctl start pigpiod
</pre>
<h3>Command-line: pigpiod</h3>
<p>Another option is to launch the pigpio daemon manually:</p> 
<pre>$ sudo pigpiod
</pre>
<p>This is for single-session-use and will not persist after a reboot. However, this method can be used to allow connections from a specific IP address, using the <b>-n</b> flag. For example:</p> 
<pre>$ sudo pigpiod -n localhost # allow localhost only
$ sudo pigpiod -n 192.168.1.65 # allow 192.168.1.65 only
$ sudo pigpiod -n localhost -n 192.168.1.65 # allow localhost and 192.168.1.65 only
</pre>
<p><b>Note:</b></p> <p>Note that running <b>sudo pigpiod</b> will not honour the Remote GPIO configuration setting (i.e. without the <b>-n</b> flag it will allow remote connections even if the remote setting is disabled), but <b>sudo systemctl</b> <b>enable pigpiod</b> or <b>sudo systemctl start pigpiod</b> will not allow remote connections unless configured accordingly.</p><h2>PREPARING THE CONTROL COMPUTER</h2>
<p>If the control computer (the computer you're running your Python code from) is a Raspberry Pi running Raspberry Pi OS (or a PC running Raspberry Pi Desktop x86 &lt;https://www.raspberrypi.org/downloads/raspberry-pi-desktop/&gt;), then you have everything you need. If you're using another Linux distribution, Mac OS or Windows then you'll need to install the pigpio &lt;http://abyz.me.uk/rpi/pigpio/python.html&gt; Python library on the PC.</p> <h3>Raspberry Pi</h3>
<p>First, update your repositories list:</p> 
<pre>$ sudo apt update
</pre>
<p>Then install GPIO Zero and the pigpio library for Python 3:</p> 
<pre>$ sudo apt install python3-gpiozero python3-pigpio
</pre>
<p>or Python 2:</p> 
<pre>$ sudo apt install python-gpiozero python-pigpio
</pre>
<p>Alternatively, install with pip:</p> 
<pre>$ sudo pip3 install gpiozero pigpio
</pre>
<p>or for Python 2:</p> 
<pre>$ sudo pip install gpiozero pigpio
</pre>
<h3>Linux</h3>
<p>First, update your distribution's repositories list. For example:</p> 
<pre>$ sudo apt update
</pre>
<p>Then install pip for Python 3:</p> 
<pre>$ sudo apt install python3-pip
</pre>
<p>or Python 2:</p> 
<pre>$ sudo apt install python-pip
</pre>
<p>(Alternatively, install pip with get-pip &lt;https://pip.pypa.io/en/stable/installing/&gt;.)</p>
<p>Next, install GPIO Zero and pigpio for Python 3:</p> 
<pre>$ sudo pip3 install gpiozero pigpio
</pre>
<p>or Python 2:</p> 
<pre>$ sudo pip install gpiozero pigpio
</pre>
<h3>Mac OS</h3>
<p>First, install pip. If you installed Python 3 using brew, you will already have pip. If not, install pip with get-pip &lt;https://pip.pypa.io/en/stable/installing/&gt;.</p>
<p>Next, install GPIO Zero and pigpio with pip:</p> 
<pre>$ pip3 install gpiozero pigpio
</pre>
<p>Or for Python 2:</p> 
<pre>$ pip install gpiozero pigpio
</pre>
<h3>Windows</h3>
<p>Modern Python installers for Windows bundle pip with Python. If pip is not installed, you can follow this guide &lt;https://projects.raspberrypi.org/en/projects/using-pip-on-windows&gt;. Next, install GPIO Zero and pigpio with pip:</p> 
<pre>C:\Users\user1&gt; pip install gpiozero pigpio
</pre>
<h2>ENVIRONMENT VARIABLES</h2>
<p>The simplest way to use devices with remote pins is to set the <b>PIGPIO_ADDR</b> environment variable to the IP address of the desired Raspberry Pi. You must run your Python script or launch your development environment with the environment variable set using the command line. For example, one of the following:</p> 
<pre>$ PIGPIO_ADDR=192.168.1.3 python3 hello.py
$ PIGPIO_ADDR=192.168.1.3 python3
$ PIGPIO_ADDR=192.168.1.3 ipython3
$ PIGPIO_ADDR=192.168.1.3 idle3 &amp;
</pre>
<p>If you are running this from a PC (not a Raspberry Pi) with gpiozero and the pigpio &lt;http://abyz.me.uk/rpi/pigpio/python.html&gt; Python library installed, this will work with no further configuration. However, if you are running this from a Raspberry Pi, you will also need to ensure the default pin factory is set to <b>PiGPIOFactory</b>. If RPi.GPIO &lt;https://pypi.python.org/pypi/RPi.GPIO&gt; is installed, this will be selected as the default pin factory, so either uninstall it, or use the <b>GPIOZERO_PIN_FACTORY</b> environment variable to override it:</p> 
<pre>$ GPIOZERO_PIN_FACTORY=pigpio PIGPIO_ADDR=192.168.1.3 python3 hello.py
</pre>
<p>This usage will set the pin factory to <b>PiGPIOFactory</b> with a default host of <b>192.168.1.3</b>. The pin factory can be changed inline in the code, as seen in the following sections.</p>
<p>With this usage, you can write gpiozero code like you would on a Raspberry Pi, with no modifications needed. For example:</p> 
<pre>from gpiozero import LED
from time import sleep
red = LED(17)
while True:
    red.on()
    sleep(1)
    red.off()
    sleep(1)
</pre>
<p>When run with:</p> 
<pre>$ PIGPIO_ADDR=192.168.1.3 python3 led.py
</pre>
<p>will flash the LED connected to pin 17 of the Raspberry Pi with the IP address <b>192.168.1.3</b>. And:</p> 
<pre>$ PIGPIO_ADDR=192.168.1.4 python3 led.py
</pre>
<p>will flash the LED connected to pin 17 of the Raspberry Pi with the IP address <b>192.168.1.4</b>, without any code changes, as long as the Raspberry Pi has the pigpio daemon running.</p>
<p><b>Note:</b></p> <p>When running code directly on a Raspberry Pi, any pin factory can be used (assuming the relevant library is installed), but when a device is used remotely, only <b>PiGPIOFactory</b> can be used, as pigpio &lt;http://abyz.me.uk/rpi/pigpio/python.html&gt; is the only pin library which supports remote GPIO.</p><h2>PIN FACTORIES</h2>
<p>An alternative (or additional) method of configuring gpiozero objects to use remote pins is to create instances of <b>PiGPIOFactory</b> objects, and use them when instantiating device objects. For example, with no environment variables set:</p> 
<pre>from gpiozero import LED
from gpiozero.pins.pigpio import PiGPIOFactory
from time import sleep
factory = PiGPIOFactory(host='192.168.1.3')
led = LED(17, pin_factory=factory)
while True:
    led.on()
    sleep(1)
    led.off()
    sleep(1)
</pre>
<p>This allows devices on multiple Raspberry Pis to be used in the same script:</p> 
<pre>from gpiozero import LED
from gpiozero.pins.pigpio import PiGPIOFactory
from time import sleep
factory3 = PiGPIOFactory(host='192.168.1.3')
factory4 = PiGPIOFactory(host='192.168.1.4')
led_1 = LED(17, pin_factory=factory3)
led_2 = LED(17, pin_factory=factory4)
while True:
    led_1.on()
    led_2.off()
    sleep(1)
    led_1.off()
    led_2.on()
    sleep(1)
</pre>
<p>You can, of course, continue to create gpiozero device objects as normal, and create others using remote pins. For example, if run on a Raspberry Pi, the following script will flash an LED on the controller Pi, and also on another Pi on the network:</p> 
<pre>from gpiozero import LED
from gpiozero.pins.pigpio import PiGPIOFactory
from time import sleep
remote_factory = PiGPIOFactory(host='192.168.1.3')
led_1 = LED(17)  # local pin
led_2 = LED(17, pin_factory=remote_factory)  # remote pin
while True:
    led_1.on()
    led_2.off()
    sleep(1)
    led_1.off()
    led_2.on()
    sleep(1)
</pre>
<p>Alternatively, when run with the environment variables <b>GPIOZERO_PIN_FACTORY=pigpio PIGPIO_ADDR=192.168.1.3</b> set, the following script will behave exactly the same as the previous one:</p> 
<pre>from gpiozero import LED
from gpiozero.pins.rpigpio import RPiGPIOFactory
from time import sleep
local_factory = RPiGPIOFactory()
led_1 = LED(17, pin_factory=local_factory)  # local pin
led_2 = LED(17)  # remote pin
while True:
    led_1.on()
    led_2.off()
    sleep(1)
    led_1.off()
    led_2.on()
    sleep(1)
</pre>
<p>Of course, multiple IP addresses can be used:</p> 
<pre>from gpiozero import LED
from gpiozero.pins.pigpio import PiGPIOFactory
from time import sleep
factory3 = PiGPIOFactory(host='192.168.1.3')
factory4 = PiGPIOFactory(host='192.168.1.4')
led_1 = LED(17)  # local pin
led_2 = LED(17, pin_factory=factory3)  # remote pin on one pi
led_3 = LED(17, pin_factory=factory4)  # remote pin on another pi
while True:
    led_1.on()
    led_2.off()
    led_3.on()
    sleep(1)
    led_1.off()
    led_2.on()
    led_3.off()
    sleep(1)
</pre>
<p>Note that these examples use the <b>LED</b> class, which takes a <i>pin</i> argument to initialise. Some classes, particularly those representing HATs and other add-on boards, do not require their pin numbers to be specified. However, it is still possible to use remote pins with these devices, either using environment variables, or the <i>pin_factory</i> keyword argument:</p> 
<pre>import gpiozero
from gpiozero import TrafficHat
from gpiozero.pins.pigpio import PiGPIOFactory
from time import sleep
gpiozero.Device.pin_factory = PiGPIOFactory(host='192.168.1.3')
th = TrafficHat()  # traffic hat on 192.168.1.3 using remote pins
</pre>
<p>This also allows you to swap between two IP addresses and create instances of multiple HATs connected to different Pis:</p> 
<pre>import gpiozero
from gpiozero import TrafficHat
from gpiozero.pins.pigpio import PiGPIOFactory
from time import sleep
remote_factory = PiGPIOFactory(host='192.168.1.3')
th_1 = TrafficHat()  # traffic hat using local pins
th_2 = TrafficHat(pin_factory=remote_factory)  # traffic hat on 192.168.1.3 using remote pins
</pre>
<p>You could even use a HAT which is not supported by GPIO Zero (such as the Sense HAT &lt;https://www.raspberrypi.org/products/sense-hat/&gt;) on one Pi, and use remote pins to control another over the network:</p> 
<pre>from gpiozero import MotionSensor
from gpiozero.pins.pigpio import PiGPIOFactory
from sense_hat import SenseHat
remote_factory = PiGPIOFactory(host='192.198.1.4')
pir = MotionSensor(4, pin_factory=remote_factory)  # remote motion sensor
sense = SenseHat()  # local sense hat
while True:
    pir.wait_for_motion()
    sense.show_message(sense.temperature)
</pre>
<p>Note that in this case, the Sense HAT code must be run locally, and the GPIO remotely.</p> <h2>REMOTE GPIO USAGE</h2>
<p>Continue to:</p> <ul> <li>Remote GPIO Recipes</li> <li>Pi Zero USB OTG</li>
</ul><h2>Author</h2>
<p>Ben Nuttall</p> <h2>Copyright</h2>
<p>2015-2025 Ben Nuttall</p>
