---
title: "usbauth(8)"
name: "usbauth"
section: "8"
letter: "u"
url: "/docs/linux/man/8-usbauth/"
description: "usbauth – USB firewall against BadUSB attacks"
---

<p>usbauth – USB firewall against BadUSB attacks</p>
 <h2>SYNOPSIS</h2>
<p>udev mode, called by udev usbauth udev-add</p><pre><code>manual mode, called by notifier
usbauth allow DEVNUM PATH
usbauth deny DEVNUM PATH
PATH: path of USB interface, example /sys/bus/usb/devices/3-2/3-2:1.0/
DEVNUM: value of attribute, example 16 (from /sys/bus/usb/devices/3-2/devnum)</code></pre><p>init mode, does apply rules for all available devices usbauth init</p><h2>DESCRIPTION</h2>
<p>It is a firewall against BadUSB attacks. <br/> A config file describes in which way USB interfaces would be accepted or denied. <br/> To the kernel an interface authorization was developed with this firewall. <br/> The firewall sets the authorization mask according to the rules.</p>
 <h2>RULES</h2>
<p><b>Attribute</b> <br/> [parameter operator value] <br/> An attribute consists of a parameter, an operator and a value.</p>
<p><b>The allow/deny rule</b> <br/> allow|deny Attribute+ <br/> A allow/deny rule have at minimum one attribute. <br/> That a allow/deny rule will enforced an USB interface must match all attributes <br/> Example: A rule describes all interfaces with the HID class 0x03.</p>
<p><b>The condition</b> <br/> condition Attribute+ case Attribute+ <br/> The first section describes the condition that must fulfilled. <br/> The second section with the keyword case defines for what interfaces the condition should apply. <br/> Example: <br/> All rules that describes HID interfaces should apply for two devices at maximum. <br/> Then the device counter must be fulfilled. The second section describes the interface class 0x03.</p>
<p><b>There are default rules</b> <br/> allow|deny all <br/> These rules for the generic case. If no other rule matches an interface.</p>

<p>Rules will checked top down. A rule at top could be overwritten by a rule at down.</p> <h2>Parameters</h2>
<p>The following parameters are defined at device section <br/> <b>busnum:</b> number of the USB bus <br/> <b>devpath:</b> nummer of the USB port <br/> <b>idVendor:</b> vendor ID, defines the vendor of the USB device <br/> <b>idProduct:</b> product ID, defines the product from a vendor <br/> <b>bDeviceClass:</b> USB device class <br/> <b>bDeviceSubClass:</b> USB device sub class <br/> <b>bDeviceProtocol:</b> USB device protocol <br/> <b>bConfigurationValue:</b> current USB configuration <br/> <b>serial:</b> serial number of the device <br/> <b>manufacturer:</b> manufacturer of device <br/> <b>product:</b> product name string <br/> <b>connect_type:</b> hotplug: external USB device, direct: internal USB device <br/> <b>bcdDevice:</b> USB protocol version <br/> <b>speed:</b> USB speed value <br/> <b>bNumConfigurations:</b> the number of available USB configurations</p>

<p>The following parameters are defined at configuration section <br/> <b>bNumInterfaces:</b> Number of available interfaces in active configuration <br/> <b>bInterfaceNumber:</b> interface number <br/> <b>bInterfaceClass:</b> interface class <br/> <b>bInterfaceSubClass:</b> current sub class of interface <br/> <b>bInterfaceProtocol:</b> In case of HID devices with this value keyboards (1) and mouses (2) could be distinct <br/> <b>bNumEndpoints:</b> number of endpoints for the interface</p>

<p>The following parameters are specific and calculated internally by the firewall. They are not available in the SysFS. <br/> They count how much devices or interfaces matches an rule. <br/> <b>intfcount:</b> Number of interfaces for an rule <br/> <b>devcount:</b> Number of devices for an rule</p>

<p>The keyword <b>anyChild</b> could be used for a parameter to check not only the own interfaces attribute, also check the silbings attribute. If one silbing mathes the rule is valid.</p>
 <h2>Operators</h2>
<p>The following operators are defined: ==, !=, &lt;=, &gt;=, &lt;, &gt; <br/> With operators two values are compared. One frome the data structure of a rule the other from an USB interface</p>
 <h2>Values</h2>
<p>The configured value will be compared with the default value type from sysfs. <br/> If not specified the type of the configured value is assumed to be in sysfs value type. <br/> Using \x as value prefix will set the configured value type as hexadecimal. <br/> Using \d as value prefix will set the configured value type as decimal. <br/> With an explicit integer value a type conversion will be done if the value type does not match the sysfs value type. <br/> Using double quotes for the configured value forces a string comparison. It allows one to specify strings containing spaces, too. <br/> Point separated integer values like 1.2.3 (e.g. for devpath) are possible, they allow also explicit type prefixing like \x1.2.3</p>
 <h2>Rule examples</h2>
<p><b>Default rule to allow everything:</b> <br/> allow all</p>
<p><b>Default rule to deny everything:</b> <br/> deny all</p>
<p><b>Every configuration file should allow hubs, only special cases should limit these:</b> <br/> allow bDeviceClass==09 bInterfaceClass==09</p>
<p><b>Interfaces with device class 0 and interface class 08 (storage) will accepted:</b> <br/> allow bDeviceClass==00 bInterfaceClass==08 <br/> allow bInterfaceClass==08 <br/> -&gt; the device class is irrelevant in this case</p>
<p><b>Two USB storage devices will accepted at specific USB ports. Not more then one storage device is allowed during a condition:</b> <br/> allow idVendor==0781 idProduct==5406 bInterfaceClass==08 busnum==3 devpath==6 <br/> allow idVendor==8564 idProduct==1000 bInterfaceClass==08 busnum==3 devpath==4 <br/> condition devcount&lt;=1 case bInterfaceClass==08 <br/> -&gt; the condition is valid for all interfaces from class 08. Interfaces must comply with the condition for enforcing the two belonging allow rules.</p>
<p><b>Allow two HID (example keyboard and mouse) devices at maximum</b> <br/> allow bInterfaceClass==03 devcount&lt;=2</p>
<p><b>Allow only one Keyboard:</b> <br/> allow bInterfaceClass==03 anyChild bInterfaceProtocol==01 devcount&lt;=1</p>
<p><b>Allow only one Mouse:</b> <br/> allow bInterfaceClass==03 bInterfaceProtocol==02 devcount&lt;=1 <br/> → The parent device children of the interface would enumerated to check for the attribute. If one matches the attribute then the rule will enforced. <br/> A keyboard should have two interfaces. The bInterfaceProtocol of the first interface is &quot;1&quot;, from the second &quot;0&quot;. br With anyChild it is possible to allow a rule matching for both interfaces. br</p>
<p><b>Allow only certain interfaces:</b> <br/> <b>Example:</b> A multi function device have three interfaces (0xFF, 0x07, 0x08). <br/> 0xFF is to scan, 0x07 is to print, and 0x08 is for storage devices connected to the multi function device. <br/> With the following rules only the 0xFF and 0x07 interfaces are allowed. The device class must be 0. <br/> allow idVendor==04b8 idProduct==089e bDeviceClass==00 bInterfaceClass==ff <br/> allow idVendor==04b8 idProduct==089e bDeviceClass==00 bInterfaceClass==07</p>
