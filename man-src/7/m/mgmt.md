---
title: "mgmt(7)"
name: "mgmt"
section: "7"
letter: "m"
url: "/docs/linux/man/7-mgmt/"
description: "mgmt – Bluetooth Management Protocol documentation"
---

<p>mgmt - Bluetooth Management Protocol documentation</p> <h2>SYNOPSIS</h2>
<p>The Bluetooth management sockets can be created by setting the hci_channel member of struct sockaddr_hci to HCI_CHANNEL_CONTROL (see hci(7)) when creating a raw HCI socket:</p><pre><code> int mgmt_create(void)
 {
     struct sockaddr_hci addr;
     int fd;
     fd = socket(PF_BLUETOOTH, SOCK_RAW | SOCK_CLOEXEC | SOCK_NONBLOCK,
                                                             BTPROTO_HCI);
     if (fd &lt; 0)
         return -errno;
     memset(&amp;addr, 0, sizeof(addr));
     addr.hci_family = AF_BLUETOOTH;
     addr.hci_dev = HCI_DEV_NONE;
     addr.hci_channel = HCI_CHANNEL_CONTROL;
     if (bind(fd, (struct sockaddr *) &amp;addr, sizeof(addr)) &lt; 0) {
         int err = -errno;
         close(fd);
         return err;
     }
     return fd;
}</code></pre><p>The process creating the mgmt socket is required to have the CAP_NET_ADMIN capability (e.g. root would have this).</p><h2>DESCRIPTION</h2>
<p>This document describes the format of data used for communicating with the kernel using a so-called Bluetooth Management sockets. These sockets are available starting with Linux kernel version 3.4</p>
<p>The following kernel versions introduced new commands, new events or important fixes to the Bluetooth Management API:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Version</td> <td style="border-right-style: solid;">Kernel Version</td> <td style="border-right-style: solid;">Commands</td> <td>Events</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1.1</td> <td style="border-right-style: solid;">3.4</td> <td style="border-right-style: solid;">Set Device ID</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1.2</td> <td style="border-right-style: solid;">3.7</td> <td style="border-right-style: solid;"></td> <td>Passkey Notify</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1.3</td> <td style="border-right-style: solid;">3.9</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1.4</td> <td style="border-right-style: solid;">3.13</td> <td style="border-right-style: solid;">Set Advertising</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Set BR/EDR</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Set Static Address</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Set Scan Parameters</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1.5</td> <td style="border-right-style: solid;">3.15</td> <td style="border-right-style: solid;">Set Secure Connections</td> <td>New Identity Resolving Key</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Set Debug Keys</td> <td>New Signature Resolving Key</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Set Privacy</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Load Identity Resolving Keys</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1.6</td> <td style="border-right-style: solid;">3.16</td> <td style="border-right-style: solid;">Get Connection Information</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1.7</td> <td style="border-right-style: solid;">3.17</td> <td style="border-right-style: solid;">Get Clock Information</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Add Device</td> <td>Device Added</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Remove Device</td> <td>Device Removed</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Load Connection Parameters</td> <td>New Connection Parameter</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Read Unconfigured Index List</td> <td>Unconfigured Index Added</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Read Controller Configuration Information</td> <td>Unconfigured Index Removed</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Set External Configuration</td> <td>New Configuration Options</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Set Public Address commands</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1.8</td> <td style="border-right-style: solid;">3.19</td> <td style="border-right-style: solid;">Start Service Discovery</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1.9</td> <td style="border-right-style: solid;">4.1</td> <td style="border-right-style: solid;">Read Local Out Of Band Extended Data</td> <td>Extended Index Added</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Read Extended Controller Index List</td> <td>Extended Index Removed</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Read Advertising Features</td> <td>Local Out Of Band Extended Data Updated</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Add Advertising</td> <td>Advertising Added</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Remove Advertising</td> <td>Advertising Removed</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1.10</td> <td style="border-right-style: solid;">4.2</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1.11</td> <td style="border-right-style: solid;">4.5</td> <td style="border-right-style: solid;">Get Advertising Size Information</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Start Limited Discovery</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1.12</td> <td style="border-right-style: solid;">4.6</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1.13</td> <td style="border-right-style: solid;">4.8</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1.14</td> <td style="border-right-style: solid;">4.9</td> <td style="border-right-style: solid;">Read Extended Controller Information</td> <td>Extended Controller Information Changed</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Set Appearance</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1.15</td> <td style="border-right-style: solid;">5.5</td> <td style="border-right-style: solid;">Get PHY Configuration</td> <td>PHY Configuration Changed</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Set PHY Configuration</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Load Blocked Keys</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1.16</td> <td style="border-right-style: solid;">5.6</td> <td style="border-right-style: solid;">Set Wideband Speech</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1.17</td> <td style="border-right-style: solid;">5.7</td> <td style="border-right-style: solid;">Read Controller Capabilities</td> <td>Experimental Feature Changed</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Read Experimental Features Information</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Set Experimental Feature</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1.18</td> <td style="border-right-style: solid;">5.8</td> <td style="border-right-style: solid;">Read Default System Configuration</td> <td>Default System Configuration Changed</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Set Default System Configuration</td> <td>Default Runtime Configuration Changed</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Read Default Runtime Configuration</td> <td>Default Runtime Configuration Changed</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Set Default Runtime Configuration</td> <td>Device Flags Changed</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Get Device Flags</td> <td>Advertisement Monitor Added</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Set Device Flags</td> <td>Advertisement Monitor Removed</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Read Advertisement Monitor Features</td> <td>Controller Suspend</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Add Advertisement Patterns Monitor</td> <td>Controller Resume</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Remove Advertisement Monitor</td> <td>Advertisement Monitor Device Found</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td>Advertisement Monitor Device Lost</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1.19</td> <td style="border-right-style: solid;">5.10</td> <td style="border-right-style: solid;">Add Extended Advertising Parameters</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Add Extended Advertising Data</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1.20</td> <td style="border-right-style: solid;">5.11</td> <td style="border-right-style: solid;">Add Advertisement Patterns Monitor With RSSI Threshold</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1.21</td> <td style="border-right-style: solid;">6.0</td> <td style="border-right-style: solid;">Set Mesh Receiver</td> <td>Mesh Device Found</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Read Mesh Features</td> <td>Mesh Packet Transmit Complete</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Transmit Mesh Packet</td> <td></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Cancel Transmit Mesh Packet</td> <td></td> </tr>
</table> <h2>Packet Structures</h2>
<p>Commands:</p> 
<pre>0    4    8   12   16   22   24   28   31   35   39   43   47
+-------------------+-------------------+-------------------+
|  Command Code     |  Controller Index |  Parameter Length |
+-------------------+-------------------+-------------------+
|                                                           |
</pre>
<p>Events:</p> 
<pre>0    4    8   12   16   22   24   28   31   35   39   43   47
+-------------------+-------------------+-------------------+
|  Event Code       |  Controller Index |  Parameter Length |
+-------------------+-------------------+-------------------+
|                                                           |
</pre>
<p>All fields are in little-endian byte order (least significant byte first).</p>
<p>Controller Index can have a special value &lt;non-controller&gt; to indicate that command or event is not related to any controller. Possible values:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0000-0xFFFE</td> <td>&lt;controller id&gt;</td> </tr> <tr> <td style="border-right-style: solid;">0xFFFF</td> <td>&lt;non-controller&gt;</td> </tr>
</table> <h2>Error Codes</h2>
<p>The following values have been defined for use with the Command Status and Command Complete events:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>Success</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>Unknown Command</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x02</td> <td>Not Connected</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x03</td> <td>Failed</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x04</td> <td>Connect Failed</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x05</td> <td>Authentication Failed</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x06</td> <td>Not Paired</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x07</td> <td>No Resources</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x08</td> <td>Timeout</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x09</td> <td>Already Connected</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0A</td> <td>Busy</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0B</td> <td>Rejected</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0C</td> <td>Not Supported</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0D</td> <td>Invalid Parameters</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0E</td> <td>Disconnected</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0F</td> <td>Not Powered</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x10</td> <td>Cancelled</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x11</td> <td>Invalid Index</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x12</td> <td>RFKilled</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x13</td> <td>Already Paired</td> </tr> <tr> <td style="border-right-style: solid;">0x14</td> <td>Permission Denied</td> </tr>
</table>
<p>As a general rule all commands generate the events as specified below, however invalid lengths or unknown commands will always generate a Command Status response (with Unknown Command or Invalid Parameters status). Sending a command with an invalid Controller Index value will also always generate a Command Status event with the Invalid Index status code.</p> <h3>Commands</h3> <h3>Read Management Version Information</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0001</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;non-controller&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
 
<dt><b>Return Parameters</b></dt> 
<dd>Version (1 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Revision (2 Octets)</dd>
</dl><p>This command returns the Management version and revision. Besides, being informational the information can be used to determine whether certain behavior has changed or bugs fixed when interacting with the kernel.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p> <h3>Read Management Supported Commands</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0002</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;non-controller&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
 
<dt><b>Return Parameters</b></dt> 
<dd>Num_Of_Commands (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Num_Of_Events (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Command[] (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>...[]</dd> 
<dt><b>...</b></dt> 
<dd>Event[] (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>...[]</dd>
</dl><p>This command returns the list of supported Management commands and events.</p>
<p>The commands Read Management Version Information and Read management Supported Commands are not included in this list. Both commands are always supported and mandatory.</p>
<p>The events Command Status and Command Complete are not included in this list. Both are implicit and mandatory.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p> <h3>Read Controller Index List</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0003</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;non-controller&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
 
<dt><b>Return Parameters</b></dt> 
<dd>Num_Controllers (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Controller_Index[] (2 Octets)</dd>
</dl><p>This command returns the list of currently known controllers. Controllers added or removed after calling this command can be monitored using the Index Added and Index Removed events.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p> <h3>Read Controller Information</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0004</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
 
<dt><b>Return Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Bluetooth_Version (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Manufacturer (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Supported_Settings (4 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Current_Settings (4 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Class_Of_Device (3 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Name (249 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Short_Name (11 Octets)</dd>
</dl><p>This command is used to retrieve the current state and basic information of a controller. It is typically used right after getting the response to the Read Controller Index List command or an Index Added event.</p>
<p>The Address parameter describes the controllers public address and it can be expected that it is set. However in case of single mode Low Energy only controllers it can be 00:00:00:00:00:00. To power on the controller in this case, it is required to configure a static address using Set Static Address command first.</p>
<p>If the public address is set, then it will be used as identity address for the controller. If no public address is available, then the configured static address will be used as identity address.</p>
<p>In the case of a dual-mode controller with public address that is configured as Low Energy only device (BR/EDR switched off), the static address is used when set and public address otherwise.</p>
<p>If no short name is set the Short_Name parameter will be empty (begin with a nul byte).</p>
<p>Current_Settings and Supported_Settings is a bitmask with currently the following available bits:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Bit</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>Powered</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td>Connectable</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">2</td> <td>Fast Connectable</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">3</td> <td>Discoverable</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">4</td> <td>Bondable</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">5</td> <td>Link Level Security (Sec. mode 3)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">6</td> <td>Secure Simple Pairing</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">7</td> <td>Basic Rate/Enhanced Data Rate</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">8</td> <td>High Speed</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">9</td> <td>Low Energy</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">10</td> <td>Advertising</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">11</td> <td>Secure Connections</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">12</td> <td>Debug Keys</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">13</td> <td>Privacy</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">14</td> <td>Controller Configuration</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">15</td> <td>Static Address</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">16</td> <td>PHY Configuration</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">17</td> <td>Wideband Speech</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">18</td> <td>Connected Isochronous Stream - Central</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">19</td> <td>Connected Isochronous Stream - Peripheral</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">20</td> <td>Isochronous Broadcaster</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">21</td> <td>Synchronized Receiver</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">22</td> <td>LL Privacy</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">23</td> <td>PAST Sender</td> </tr> <tr> <td style="border-right-style: solid;">24</td> <td>PAST Receiver</td> </tr>
</table>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Set Powered</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0005</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Powered (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Current_Settings (4 Octets)</dd>
</dl><p>This command is used to power on or off a controller. The allowed Powered command parameter values are 0x00 and 0x01. All other values will return Invalid Parameters.</p>
<p>If discoverable setting is activated with a timeout, then switching the controller off will expire this timeout and disable discoverable.</p>
<p>Settings programmed via Set Advertising and Add/Remove Advertising while the controller was powered off will be activated when powering the controller on.</p>
<p>Switching the controller off will permanently cancel and remove all advertising instances with a timeout set, i.e. time limited advertising instances are not being remembered across power cycles. Advertising Removed events will be issued accordingly.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Busy</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Set Discoverable</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0006</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Discoverable (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Timeout (2 Octets)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Current_Settings (4 Octets)</dd>
</dl><p>This command is used to set the discoverable property of a controller. The allowed Discoverable command parameter values are:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>Not Discoverable</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>General Discoverable</td> </tr> <tr> <td style="border-right-style: solid;">0x02 (since 1.4)</td> <td>Limited Discoverable</td> </tr>
</table>
<p>Timeout is the time in seconds and is only meaningful when Discoverable is set to 0x01 or 0x02. Providing a timeout with 0x00 return Invalid Parameters. For 0x02, the timeout value is required.</p>
<p>This command is only available for BR/EDR capable controllers (e.g. not for single-mode LE ones). It will return Not Supported otherwise.</p>
<p>This command can be used when the controller is not powered and all settings will be programmed once powered.</p>
<p>However using a timeout when the controller is not powered will return Not Powered error.</p>
<p>When switching discoverable on and the connectable setting is off it will return Rejected error.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Busy</b></dt> 
 
<dt><b>Rejected</b></dt> 
 
<dt><b>Not Supported</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Not Powered</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Set Connectable</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0007</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Connectable (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Current_Settings (4 Octets)</dd>
</dl><p>This command is used to set the connectable property of a controller. The allowed Connectable command parameter values are 0x00 and 0x01. All other values will return Invalid Parameters.</p>
<p>This command is available for BR/EDR, LE-only and also dual mode controllers. For BR/EDR is changes the page scan setting and for LE controllers it changes the advertising type. For dual mode controllers it affects both settings.</p>
<p>For LE capable controllers the connectable setting takes effect when advertising is enabled (peripheral) or when directed advertising events are received (central).</p>
<p>This command can be used when the controller is not powered and all settings will be programmed once powered.</p>
<p>When switching connectable off, it will also switch off the discoverable setting. Switching connectable back on will not restore a previous discoverable. It will stay off and needs to be manually switched back on.</p>
<p>When switching connectable off, it will expire a discoverable setting with a timeout.</p>
<p>This setting does not affect known devices from Add Device command. These devices are always allowed to connect.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Busy</b></dt> 
 
<dt><b>Not Supported</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Set Fast Connectable</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0008</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Enable (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Current_Settings (4 Octets)</dd>
</dl><p>This command is used to set the controller into a connectable state where the page scan parameters have been set in a way to favor faster connect times with the expense of higher power consumption.</p>
<p>The allowed values of the Enable command parameter are 0x00 and 0x01. All other values will return Invalid Parameters.</p>
<p>This command is only available for BR/EDR capable controllers (e.g. not for single-mode LE ones). It will return Not Supported otherwise.</p>
<p>This command can be used when the controller is not powered and all settings will be programmed once powered.</p>
<p>The setting will be remembered during power down/up toggles.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Failed</b></dt> 
 
<dt><b>Busy</b></dt> 
 
<dt><b>Not Supported</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Set Bondable</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0009</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Bondable (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Current_Settings (4 Octets)</dd>
</dl><p>This command is used to set the bondable property of an controller. The allowed values for the Bondable command parameter are 0x00 and 0x01. All other values will return Invalid Parameters.</p>
<p>This command can be used when the controller is not powered and all settings will be programmed once powered.</p>
<p>Turning bondable on will not automatically switch the controller into connectable mode. That needs to be done separately.</p>
<p>The setting will be remembered during power down/up toggles.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Set Link Security</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x000A</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Link_Security (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Current_Settings (4 Octets)</dd>
</dl><p>This command is used to either enable or disable link level security for an controller (also known as Security Mode 3). The allowed values for the Link_Security command parameter are 0x00 and 0x01. All other values will return Invalid Parameters.</p>
<p>This command is only available for BR/EDR capable controllers (e.g. not for single-mode LE ones). It will return Not Supported otherwise.</p>
<p>This command can be used when the controller is not powered and all settings will be programmed once powered.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Busy</b></dt> 
 
<dt><b>Not Supported</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Set Secure Simple Pairing</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x000B</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Secure_Simple_Pairing (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Current_Settings (4 Octets)</dd>
</dl><p>This command is used to enable/disable Secure Simple Pairing support for a controller. The allowed values for the Secure_Simple_Pairing command parameter are 0x00 and 0x01. All other values will return Invalid Parameters.</p>
<p>This command is only available for BR/EDR capable controllers supporting the core specification version 2.1 or greater (e.g. not for single-mode LE controllers or pre-2.1 ones).</p>
<p>This command can be used when the controller is not powered and all settings will be programmed once powered.</p>
<p>In case the controller does not support Secure Simple Pairing, the command will fail regardless with Not Supported error.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Busy</b></dt> 
 
<dt><b>Not Supported</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Set High Speed</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x000C</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>High_Speed (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Current_Settings (4 Octets)</dd>
</dl><p>This command is used to enable/disable Bluetooth High Speed support for a controller. The allowed values for the High_Speed command parameter are 0x00 and 0x01. All other values will return Invalid Parameters.</p>
<p>This command is only available for BR/EDR capable controllers (e.g. not for single-mode LE ones).</p>
<p>This command can be used when the controller is not powered and all settings will be programmed once powered.</p>
<p>To enable High Speed support, it is required that Secure Simple Pairing support is enabled first. High Speed support is not possible for connections without Secure Simple Pairing.</p>
<p>When switching Secure Simple Pairing off, the support for High Speed will be switched off as well. Switching Secure Simple Pairing back on, will not re-enable High Speed support. That needs to be done manually.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Not Supported</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Set Low Energy</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x000D</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Low_Energy (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Current_Settings (4 Octets)</dd>
</dl><p>This command is used to enable/disable Low Energy support for a controller. The allowed values of the Low_Energy command parameter are 0x00 and 0x01. All other values will return Invalid Parameters.</p>
<p>This command is only available for LE capable controllers and will yield in a Not Supported error otherwise.</p>
<p>This command can be used when the controller is not powered and all settings will be programmed once powered.</p>
<p>In case the kernel subsystem does not support Low Energy or the controller does not either, the command will fail regardless.</p>
<p>Disabling LE support will permanently disable and remove all advertising instances configured with the Add Advertising command. Advertising Removed events will be issued accordingly.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Busy</b></dt> 
 
<dt><b>Not Supported</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Set Device Class</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x000E</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Major_Class (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Minor_Class (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Class_Of_Device (3 Octets)</dd>
</dl><p>This command is used to set the major and minor device class for BR/EDR capable controllers.</p>
<p>This command will also implicitly disable caching of pending CoD and EIR updates.</p>
<p>This command is only available for BR/EDR capable controllers (e.g. not for single-mode LE ones).</p>
<p>This command can be used when the controller is not powered and all settings will be programmed once powered.</p>
<p>In case the controller is powered off, 0x000000 will be returned for the class of device parameter. And after power on the new value will be announced via class of device changed event.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Busy</b></dt> 
 
<dt><b>Not Supported</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Set Local Name</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x000F</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Name (249 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Short_Name (11 Octets)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Name (249 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Short_Name (11 Octets)</dd>
</dl><p>This command is used to set the local name of a controller. The command parameters also include a short name which will be used in case the full name doesn't fit within EIR/AD data.</p>
<p>The name parameters need to always end with a null byte (failure to do so will cause the command to fail).</p>
<p>This command can be used when the controller is not powered and all settings will be programmed once powered.</p>
<p>The values of name and short name will be remembered when switching the controller off and back on again. So the name and short name only have to be set once when a new controller is found and will stay until removed.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Add UUID</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0010</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>UUID (16 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>SVC_Hint (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Class_Of_Device (3 Octets)</dd>
</dl><p>This command is used to add a UUID to be published in EIR data. The accompanied SVC_Hint parameter is used to tell the kernel whether the service class bits of the Class of Device value need modifying due to this UUID.</p>
<p>This command can be used when the controller is not powered and all settings will be programmed once powered.</p>
<p>In case the controller is powered off, 0x000000 will be returned for the class of device parameter. And after power on the new value will be announced via class of device changed event.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Busy</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Remove UUID</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0011</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>UUID (16 Octets)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Class_Of_Device (3 Octets)</dd>
</dl><p>This command is used to remove a UUID previously added using the Add UUID command.</p>
<p>When the UUID parameter is an empty UUID (16 x 0x00), then all previously loaded UUIDs will be removed.</p>
<p>This command can be used when the controller is not powered and all settings will be programmed once powered.</p>
<p>In case the controller is powered off, 0x000000 will be returned for the class of device parameter. And after power on the new value will be announced via class of device changed event.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Busy</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Load Link Keys</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0012</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Debug_Keys (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Key_Count (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address[] (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type[] (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Key_Type[] (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Value[] (16 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>PIN_Length[] (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>...[]</dd> 
<dt><b>Return Parameters</b></dt> 

</dl><p>This command is used to feed the kernel with currently known link keys. The command does not need to be called again upon the receipt of New Link Key events since the kernel updates its list automatically.</p>
<p>The Debug_Keys parameter is used to tell the kernel whether to accept the usage of debug keys or not. The allowed values for this parameter are 0x00 and 0x01. All other values will return an Invalid Parameters response.</p>
<p>Usage of the Debug_Keys parameter is deprecated and has been replaced with the Set Debug Keys command. When setting the Debug_Keys option via Load Link Keys command it has the same affect as setting it via Set Debug Keys and applies to all keys in the system.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td>Reserved (not in use)</td> </tr> <tr> <td style="border-right-style: solid;">2</td> <td>Reserved (not in use)</td> </tr>
</table>
<p>Public and random LE addresses are not valid and will be rejected.</p>
<p>Currently defined Key_Type values are:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>Combination key</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>Local Unit key</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x02</td> <td>Remote Unit key</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x03</td> <td>Debug Combination key</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x04</td> <td>Unauthenticated Combination key from P-192</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x05</td> <td>Authenticated Combination key from P-192</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x06</td> <td>Changed Combination key</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x07</td> <td>Unauthenticated Combination key from P-256</td> </tr> <tr> <td style="border-right-style: solid;">0x08</td> <td>Authenticated Combination key from P-256</td> </tr>
</table>
<p>This command can be used when the controller is not powered.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Load Long Term Keys</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0013</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Key_Count (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address[] (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type[] (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Key_Type[] (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Central[] (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Encryption_Size[] (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Encryption_Diversifier[] (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Random_Number[] (8 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Value[] (16 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>...[]</dd> 
<dt><b>Return Parameters</b></dt> 

</dl><p>This command is used to feed the kernel with currently known (SMP) Long Term Keys. The command does not need to be called again upon the receipt of New Long Term Key events since the kernel updates its list automatically.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>Reserved (not in use)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>The provided Address and Address_Type are the identity of a device. So either its public address or static random address.</p>
<p>Unresolvable random addresses and resolvable random addresses are not valid and will be rejected.</p>
<p>Currently defined Key_Type values are:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>Unauthenticated key</td> </tr> <tr> <td style="border-right-style: solid;">0x01</td> <td>Authenticated key</td> </tr>
</table>
<p>This command can be used when the controller is not powered.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Disconnect</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0014</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd>
</dl><p>This command is used to force the disconnection of a currently connected device.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>This command can only be used when the controller is powered.</p>
<p>This command generates a Command Complete event on success or failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Not Connected</b></dt> 
 
<dt><b>Busy</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Not Powered</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Get Connections</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0015</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
 
<dt><b>Return Parameters</b></dt> 
<dd>Connection_Count (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address[] (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type[] (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>...[]</dd>
</dl><p>This command is used to retrieve a list of currently connected devices.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>For devices using resolvable random addresses with a known identity resolving key, the Address and Address_Type will contain the identity information.</p>
<p>This command can only be used when the controller is powered.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Not Powered</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>PIN Code Reply</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0016</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>PIN_Length (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>PIN_Code (16 Octets)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd>
</dl><p>This command is used to respond to a PIN Code request event.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>This command can only be used when the controller is powered.</p>
<p>This command generates a Command Complete event on success or failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Not Connected</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Not Powered</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>PIN Code Negative Reply</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0017</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd>
</dl><p>This command is used to return a negative response to a PIN Code Request event.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>This command can only be used when the controller is powered.</p>
<p>This command generates a Command Complete event on success or failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Not Connected</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Not Powered</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Set IO Capability</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0018</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>IO_Capability (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 

</dl><p>This command is used to set the IO Capability used for pairing. The command accepts both SSP and SMP values.</p>
<p>Possible values for the IO_Capability parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>DisplayOnly</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>DisplayYesNo</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x02</td> <td>KeyboardOnly</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x03</td> <td>NoInputNoOutput</td> </tr> <tr> <td style="border-right-style: solid;">0x04</td> <td>KeyboardDisplay</td> </tr>
</table>
<p>Passing a value 0x04 (KeyboardDisplay) will cause the kernel to convert it to 0x01 (DisplayYesNo) in the case of a BR/EDR connection (as KeyboardDisplay is specific to SMP).</p>
<p>This command can be used when the controller is not powered.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Pair Device</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0019</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>IO_Capability (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd>
</dl><p>This command is used to trigger pairing with a remote device. The IO_Capability command parameter is used to temporarily (for this pairing event only) override the global IO Capability (set using the Set IO Capability command).</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>Possible values for the IO_Capability parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>DisplayOnly</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>DisplayYesNo</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x02</td> <td>KeyboardOnly</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x03</td> <td>NoInputNoOutput</td> </tr> <tr> <td style="border-right-style: solid;">0x04</td> <td>KeyboardDisplay</td> </tr>
</table>
<p>Passing a value 0x04 (KeyboardDisplay) will cause the kernel to convert it to 0x01 (DisplayYesNo) in the case of a BR/EDR connection (as KeyboardDisplay is specific to SMP).</p>
<p>The Address and Address_Type of the return parameters will return the identity address if known. In case of resolvable random address given as command parameters and the remote provides an identity resolving key, the return parameters will provide the resolved address.</p>
<p>To allow tracking of which resolvable random address changed into which identity address, the New Identity Resolving Key event will be sent before receiving Command Complete event for this command.</p>
<p>This command can only be used when the controller is powered.</p>
<p>This command generates a Command Complete event on success or failure.</p>
<p>Reject status is used when requested transport is not enabled.</p>
<p>Not Supported status is used if controller is not capable with requested transport.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Rejected</b></dt> 
 
<dt><b>Not Supported</b></dt> 
 
<dt><b>Connect Failed</b></dt> 
 
<dt><b>Busy</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Not Powered</b></dt> 
 
<dt><b>Invalid Index</b></dt> 
 
<dt><b>Already Paired</b></dt> 

</dl><h3>Cancel Pair Device</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x001A</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd>
</dl><p>The Address and Address_Type parameters should match what was given to a preceding Pair Device command.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>This command can only be used when the controller is powered.</p>
<p>This command generates a Command Complete event on success or failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Not Powered</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Unpair Device</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x001B</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Disconnect (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd>
</dl><p>Removes all keys associated with the remote device.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>The Disconnect parameter tells the kernel whether to forcefully disconnect any existing connections to the device. It should in practice always be 1 except for some special GAP qualification test-cases where a key removal without disconnecting is needed.</p>
<p>When unpairing a device its link key, long term key and if provided identity resolving key will be purged.</p>
<p>For devices using resolvable random addresses where the identity resolving key was available, after this command they will now no longer be resolved. The device will essentially become private again.</p>
<p>This command can only be used when the controller is powered.</p>
<p>This command generates a Command Complete event on success or failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Not Paired</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Not Powered</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>User Confirmation Reply</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x001C</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd>
</dl><p>This command is used to respond to a User Confirmation Request event.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>This command can only be used when the controller is powered.</p>
<p>This command generates a Command Complete event on success or failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Not Connected</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Not Powered</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>User Confirmation Negative Reply</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x001D</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd>
</dl><p>This command is used to return a negative response to a User Confirmation Request event.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>This command can only be used when the controller is powered.</p>
<p>This command generates a Command Complete event on success or failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Not Connected</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Not Powered</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>User Passkey Reply</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x001E</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Passkey (4 Octets)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd>
</dl><p>This command is used to respond to a User Confirmation Passkey Request event.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 widths auto 168u</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>This command can only be used when the controller is powered.</p>
<p>This command generates a Command Complete event on success or failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Not Connected</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Not Powered</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>User Passkey Negative Reply</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x001F</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd>
</dl><p>This command is used to return a negative response to a User Passkey Request event.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>This command can only be used when the controller is powered.</p>
<p>This command generates a Command Complete event on success or failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Not Connected</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Not Powered</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Read Local Out Of Band Data</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0020</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
 
<dt><b>Return Parameters</b></dt> 
<dd>Hash_192 (16 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Randomizer_192 (16 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Hash_256 (16 Octets, Optional)</dd> 
<dt><b>...</b></dt> 
<dd>Randomizer_256 (16 Octets, Optional)</dd>
</dl><p>This command is used to read the local Out of Band data.</p>
<p>This command can only be used when the controller is powered.</p>
<p>If Secure Connections support is enabled, then this command will return P-192 versions of hash and randomizer as well as P-256 versions of both.</p>
<p>Values returned by this command become invalid when the controller is powered down. After each power-cycle it is required to call this command again to get updated values.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Not Supported</b></dt> 
 
<dt><b>Busy</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Not Powered</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Add Remote Out Of Band Data</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0021</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Hash_192 (16 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Randomizer_192 (16 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Hash_256 (16 Octets, Optional)</dd> 
<dt><b>...</b></dt> 
<dd>Randomizer_256 (16 Octets, Optional)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd>
</dl><p>This command is used to provide Out of Band data for a remote device.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>Provided Out Of Band data is persistent over power down/up toggles.</p>
<p>This command also accept optional P-256 versions of hash and randomizer. If they are not provided, then they are set to zero value.</p>
<p>The P-256 versions of both can also be provided when the support for Secure Connections is not enabled. However in that case they will never be used.</p>
<p>To only provide the P-256 versions of hash and randomizer, it is valid to leave both P-192 fields as zero values. If Secure Connections is disabled, then of course this is the same as not providing any data at all.</p>
<p>When providing data for remote LE devices, then the Hash_192 and Randomizer_192 fields are not used and shell be set to zero.</p>
<p>The Hash_256 and Randomizer_256 fields can be used for LE secure connections Out Of Band data. If only LE secure connections data is provided the Hash_P192 and Randomizer_P192 fields can be set to zero. Currently there is no support for providing the Security Manager TK Value for LE legacy pairing.</p>
<p>If Secure Connections Only mode has been enabled, then providing Hash_P192 and Randomizer_P192 is not allowed. They are required to be set to zero values.</p>
<p>This command can be used when the controller is not powered and all settings will be programmed once powered.</p>
<p>This command generates a Command Complete event on success or failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Failed</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Not Powered</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Remove Remote Out Of Band Data</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0022</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd>
</dl><p>This command is used to remove data added using the Add Remote Out Of Band Data command.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>When the Address parameter is 00:00:00:00:00:00, then all previously added data will be removed.</p>
<p>This command can be used when the controller is not powered and all settings will be programmed once powered.</p>
<p>This command generates a Command Complete event on success or failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Not Powered</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Start Discovery</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0023</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Address_Type (1 Octet)</dd>
</dl><p>This command is used to start the process of discovering remote devices. A Device Found event will be sent for each discovered device.</p>
<p>Possible values for the Address_Type parameter are a bit-wise or of the following bits:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Bit</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">2</td> <td>LE Random</td> </tr>
</table>
<p>By combining these e.g. the following values are possible:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x06</td> <td>LE (public &amp; random)</td> </tr> <tr> <td style="border-right-style: solid;">0x07</td> <td>BR/EDR/LE (interleaved discovery)</td> </tr>
</table>
<p>This command can only be used when the controller is powered.</p>
<p>This command generates a Command Complete event on success or failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Busy</b></dt> 
 
<dt><b>Not Supported</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Not Powered</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Stop Discovery</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0024</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Address_Type (1 Octet)</dd>
</dl><p>This command is used to stop the discovery process started using the Start Discovery command.</p>
<p>This command can only be used when the controller is powered.</p>
<p>This command generates a Command Complete event on success or failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Rejected</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Confirm Name</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0025</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Name_Known (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd>
</dl><p>This command is only valid during device discovery and is expected for each Device Found event with the Confirm Name flag set.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>The Name_Known parameter should be set to 0x01 if user space knows the name for the device and 0x00 if it doesn't. If set to 0x00 the kernel will perform a name resolving procedure for the device in question.</p>
<p>This command can only be used when the controller is powered.</p>
<p>This command generates a Command Complete event on success or failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Failed</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Block Device</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0026</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd>
</dl><p>This command is used to add a device to the list of devices which should be blocked from being connected to the local controller.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>For Low Energy devices, the blocking of a device takes precedence over auto-connection actions provided by Add Device. Blocked devices will not be auto-connected or even reported when found during background scanning. If the controller is connectable direct advertising from blocked devices will also be ignored.</p>
<p>Connections created from advertising of the controller will be dropped if the device is blocked.</p>
<p>This command can be used when the controller is not powered.</p>
<p>This command generates a Command Complete event on success or failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Failed</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Unblock Device</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0027</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd>
</dl><p>This command is used to remove a device from the list of blocked devices (where it was added to using the Block Device command).</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>When the Address parameter is 00:00:00:00:00:00, then all previously blocked devices will be unblocked.</p>
<p>This command can be used when the controller is not powered.</p>
<p>This command generates a Command Complete event on success or failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Set Device ID</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0028</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Source (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Vendor (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Product (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Version (2 Octets)</dd> 
<dt><b>Return Parameters</b></dt> 

</dl><p>This command can be used when the controller is not powered and all settings will be programmed once powered.</p>
<p>The Source parameter selects the organization that assigned the Vendor parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0000</td> <td>Disable Device ID</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0001</td> <td>Bluetooth SIG</td> </tr> <tr> <td style="border-right-style: solid;">0x0002</td> <td>USB Implementer's Forum</td> </tr>
</table>
<p>The information is put into the EIR data. If the controller does not support EIR or if SSP is disabled, this command will still succeed. The information is stored for later use and will survive toggling SSP on and off.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Set Advertising (since 1.4)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0029</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Advertising (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Current_Settings (4 Octets)</dd>
</dl><p>This command is used to enable LE advertising on a controller that supports it. The allowed values for the Advertising command parameter are:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>Disable advertising</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>Enables advertising</td> </tr> <tr> <td style="border-right-style: solid;">0x02 (since 1.9)</td> <td>Enabled advertising in connectable mode</td> </tr>
</table>
<p>Using value 0x01 means that when connectable setting is disabled, the advertising happens with undirected non-connectable advertising packets and a non-resolvable random address is used. If connectable setting is enabled, then undirected connectable advertising packets and the identity address or resolvable private address are used.</p>
<p>LE Devices configured via Add Device command with Action 0x01 have no effect when using Advertising value 0x01 since only the connectable setting is taken into account.</p>
<p>To utilize undirected connectable advertising without changing the connectable setting, the value 0x02 can be utilized. It makes the device connectable via LE without the requirement for being connectable on BR/EDR (and/or LE).</p>
<p>The value 0x02 should be the preferred mode of operation when implementing peripheral mode.</p>
<p>Using this command will temporarily deactivate any configuration made by the Add Advertising command. This command takes precedence. Once a Set Advertising command with value 0x00 is issued any previously made configurations via Add/Remove Advertising, including such changes made while Set Advertising was active, will be re-enabled.</p>
<p>A pre-requisite is that LE is already enabled, otherwise this command will return a &quot;rejected&quot; response.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Busy</b></dt> 
 
<dt><b>Rejected</b></dt> 
 
<dt><b>Not Supported</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Set BR/EDR (since 1.4)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x002A</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>BR/EDR (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Current_Settings (4 Octets)</dd>
</dl><p>This command is used to enable or disable BR/EDR support on a dual-mode controller. The allowed values for the Advertising command parameter are 0x00 and 0x01. All other values will return Invalid Parameters.</p>
<p>A pre-requisite is that LE is already enabled, otherwise this command will return a &quot;rejected&quot; response. Enabling BR/EDR can be done both when powered on and powered off, however disabling it can only be done when powered off (otherwise the command will again return &quot;rejected&quot;). Disabling BR/EDR will automatically disable all other BR/EDR related settings.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Busy</b></dt> 
 
<dt><b>Rejected</b></dt> 
 
<dt><b>Not Supported</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Set Static Address (since 1.4)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x002B</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Current_Settings (4 Octets)</dd>
</dl><p>This command allows for setting the static random address. It is only supported on controllers with LE support. The static random address is suppose to be valid for the lifetime of the controller or at least until the next power cycle. To ensure such behavior, setting of the address is limited to when the controller is powered off.</p>
<p>The special BDADDR_ANY address (00:00:00:00:00:00) can be used to disable the static address.</p>
<p>When a controller has a public address (which is required for all dual-mode controllers), this address is not used. If a dual-mode controller is configured as Low Energy only devices (BR/EDR has been switched off), then the static address is used. Only when the controller information reports BDADDR_ANY (00:00:00:00:00:00), it is required to configure a static address first.</p>
<p>If privacy mode is enabled and the controller is single mode LE only without a public address, the static random address is used as identity address.</p>
<p>The Static Address flag from the current settings can also be used to determine if the configured static address is in use or not.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Rejected</b></dt> 
 
<dt><b>Not Supported</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Set Scan Parameters (since 1.4)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x002C</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Interval (2 Octets) Window (2 Octets)</dd> 
<dt><b>Return Parameters</b></dt> 

</dl><p>This command allows for setting the Low Energy scan parameters used for connection establishment and passive scanning. It is only supported on controllers with LE support.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Rejected</b></dt> 
 
<dt><b>Not Supported</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Set Secure Connections (since 1.5)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x002D</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Secure_Connections (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Current_Settings (4 Octets)</dd>
</dl><p>This command is used to enable/disable Secure Connections support for a controller. The allowed values for the Secure_Connections command parameter are 0x00, 0x01 and 0x02. All other values will return Invalid Parameters.</p>
<p>The value 0x00 disables Secure Connections, the value 0x01 enables Secure Connections and the value 0x02 enables Secure Connections Only mode.</p>
<p>This command is only available for LE capable controllers as well as controllers supporting the core specification version 4.1 or greater.</p>
<p>This command can be used when the controller is not powered and all settings will be programmed once powered.</p>
<p>In case the controller does not support Secure Connections the command will fail regardless with Not Supported error.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Busy</b></dt> 
 
<dt><b>Not Supported</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Set Debug Keys (since 1.5)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x002E</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Debug_Keys (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Current_Settings (4 Octets)</dd>
</dl><p>This command is used to tell the kernel whether to accept the usage of debug keys or not. The allowed values for this parameter are:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>Discard keys on disconnect</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>Discard keys on reboot</td> </tr> <tr> <td style="border-right-style: solid;">0x02 (since 1.7)</td> <td>Discard keys on reboot (SSP debug mode)</td> </tr>
</table>
<p>With a value of 0x00 any generated debug key will be discarded as soon as the connection terminates.</p>
<p>With a value of 0x01 generated debug keys will be kept and can be used for future connections. However debug keys are always marked as non persistent and should not be stored. This means a reboot or changing the value back to 0x00 will delete them.</p>
<p>With a value of 0x02 generated debug keys will be kept and can be used for future connections. This has the same affect as with value 0x01. However in addition this value will also enter the controller mode to generate debug keys for each new pairing. Changing the value back to 0x01 or 0x00 will disable the controller mode for generating debug keys.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Busy</b></dt> 
 
<dt><b>Not Supported</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Set Privacy (since 1.5)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x002F</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Privacy (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Identity_Resolving_Key (16 Octets)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Current_Settings (4 Octets)</dd>
</dl><p>This command is used to enable Low Energy Privacy feature using resolvable private addresses.</p>
<p>The value 0x00 disables privacy mode, the values 0x01 and 0x02 enable privacy mode.</p>
<p>With value 0x01 the kernel will always use the privacy mode. This means resolvable private address is used when the controller is discoverable and also when pairing is initiated.</p>
<p>With value 0x02 the kernel will use a limited privacy mode with a resolvable private address except when the controller is bondable and discoverable, in which case the identity address is used.</p>
<p>Exposing the identity address when bondable and discoverable or during initiated pairing can be a privacy issue. For dual-mode controllers this can be neglected since its public address will be exposed over BR/EDR anyway. The benefit of exposing the identity address for pairing purposes is that it makes matching up devices with dual-mode topology during device discovery now possible.</p>
<p>If the privacy value 0x02 is used, then also the GATT database should expose the Privacy Characteristic so that remote devices can determine if the privacy feature is in use or not.</p>
<p>When the controller has a public address (mandatory for dual-mode controllers) it is used as identity address. In case the controller is single mode LE only without a public address, it is required to configure a static random address first. The privacy mode can only be enabled when an identity address is available.</p>
<p>The Identity_Resolving_Key is the local key assigned for the local resolvable private address.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Busy</b></dt> 
 
<dt><b>Not Supported</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Load Identity Resolving Keys (since 1.5)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0030</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Key_Count (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address[] (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type[] (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Value[] (16 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>...[]</dd> 
<dt><b>Return Parameters</b></dt> 

</dl><p>This command is used to feed the kernel with currently known identity resolving keys. The command does not need to be called again upon the receipt of New Identity Resolving Key events since the kernel updates its list automatically.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>Reserved (not in use)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>The provided Address and Address_Type are the identity of a device. So either its public address or static random address.</p>
<p>Unresolvable random addresses and resolvable random addresses are not valid and will be rejected.</p>
<p>This command can be used when the controller is not powered.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Get Connection Information (since 1.6)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0031</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>RSSI (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>TX_Power (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Max_TX_Power (1 Octet)</dd>
</dl><p>This command is used to get connection information.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>Reserved (not in use)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>TX_Power and Max_TX_Power can be set to 127 if values are invalid or unknown. A value of 127 for RSSI indicates that it is not available.</p>
<p>This command generates a Command Complete event on success and on failure. In case of failure only Address and Address_Type fields are valid and values of remaining parameters are considered invalid and shall be ignored.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Not Connected</b></dt> 
 
<dt><b>Not Powered</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Get Clock Information (since 1.7)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0032</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Local_Clock (4 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Piconet_Clock (4 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Accuracy (2 Octets)</dd>
</dl><p>This command is used to get local and piconet clock information.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>Reserved (not in use)</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>Reserved (not in use)</td> </tr>
</table>
<p>The Accuracy can be set to 0xffff which means the value is unknown.</p>
<p>If the Address is set to 00:00:00:00:00:00, then only the Local_Clock field has a valid value. The Piconet_Clock and Accuracy fields are invalid and shall be ignored.</p>
<p>This command generates a Command Complete event on success and on failure. In case of failure only Address and Address_Type fields are valid and values of remaining parameters are considered invalid and shall be ignored.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Not Connected</b></dt> 
 
<dt><b>Not Powered</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Add Device (since 1.7)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0033</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Action (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd>
</dl><p>This command is used to add a device to the action list. The action list allows scanning for devices and enables incoming connections from known devices.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>Possible values for the Action parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>Background scan for device</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>Allow incoming connection</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>Auto-connect remote device</td> </tr>
</table>
<p>With the Action 0x00, when the device is found, a new Device Found event will be sent indicating this device is available. This action is only valid for LE Public and LE Random address types.</p>
<p>With the Action 0x01, the device is allowed to connect. For BR/EDR address type this means an incoming connection. For LE Public and LE Random address types, a connection will be established to devices using directed advertising. If successful a Device Connected event will be sent.</p>
<p>With the Action 2, when the device is found, it will be connected and if successful a Device Connected event will be sent. This action is only valid for LE Public and LE Random address types.</p>
<p>When a device is blocked using Block Device command, then it is valid to add the device here, but all actions will be ignored until the device is unblocked.</p>
<p>Devices added with Action 1 are allowed to connect even if the connectable setting is off. This acts as list of known trusted devices.</p>
<p>This command can be used when the controller is not powered and all settings will be programmed once powered.</p>
<p>This command generates a Command Complete event on success or failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Failed</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Remove Device (since 1.7)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0034</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd>
</dl><p>This command is used to remove a device from the action list previously added by using the Add Device command.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>When the Address parameter is 00:00:00:00:00:00, then all previously added devices will be removed.</p>
<p>This command can be used when the controller is not powered and all settings will be programmed once powered.</p>
<p>This command generates a Command Complete event on success or failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Load Connection Parameters (since 1.7)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0035</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Param_Count (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address[] (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type[] (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Min_Connection_Interval[] (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Max_Connection_Interval[] (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Connection_Latency[] (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Supervision_Timeout[] (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>...[]</dd> 
<dt><b>Return Parameters</b></dt> 

</dl><p>This command is used to load connection parameters from several devices into kernel. Currently this is only supported on controllers with Low Energy support.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>The provided Address and Address_Type are the identity of a device. So either its public address or static random address.</p>
<p>The Min_Connection_Interval, Max_Connection_Interval, Connection_Latency and Supervision_Timeout parameters should be configured as described in Core 4.1 spec, Vol 2, 7.8.12.</p>
<p>This command can be used when the controller is not powered.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 
 
<dt><b>Not Supported</b></dt> 

</dl><h3>Read Unconfigured Controller Index List (since 1.7)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0036</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;non-controller&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
 
<dt><b>Return Parameters</b></dt> 
<dd>Num_Controllers (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Controller_Index[i] (2 Octets)</dd>
</dl><p>This command returns the list of currently unconfigured controllers. Unconfigured controllers added after calling this command can be monitored using the Unconfigured Index Added event.</p>
<p>An unconfigured controller can either move to a configured state by indicating Unconfigured Index Removed event followed by an Index Added event; or it can be removed from the system which would be indicated by the Unconfigured Index Removed event.</p>
<p>Only controllers that require configuration will be listed with this command. A controller that is fully configured will not be listed even if it supports configuration changes.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p> <h3>Read Controller Configuration Information (since 1.7)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0037</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
 
<dt><b>Return Parameters</b></dt> 
<dd>Manufacturer (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Supported_Options (4 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Missing_Options (4 Octets)</dd>
</dl><p>This command is used to retrieve the supported configuration options of a controller and the missing configuration options.</p>
<p>The missing options are required to be configured before the controller is considered fully configured and ready for standard operation. The command is typically used right after getting the response to Read Unconfigured Controller Index List command or Unconfigured Index Added event.</p>
<p>Supported_Options and Missing_Options is a bitmask with currently the following available bits:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Bit</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>External configuration</td> </tr> <tr> <td style="border-right-style: solid;">1</td> <td>Bluetooth public address configuration</td> </tr>
</table>
<p>It is valid to call this command on controllers that do not require any configuration. It is possible that a fully configured controller offers additional support for configuration.</p>
<p>For example a controller may contain a valid Bluetooth public device address, but also allows to configure it from the host stack. In this case the general support for configurations will be indicated by the Controller Configuration settings. For controllers where no configuration options are available that setting option will not be present.</p>
<p>When all configurations have been completed and as a result the Missing_Options mask would become empty, then the now ready controller will be announced via Index Added event.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Set External Configuration (since 1.7)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0038</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Configuration (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Missing_Options (4 Octets)</dd>
</dl><p>This command allows to change external configuration option to indicate that a controller is now configured or unconfigured.</p>
<p>The value 0x00 sets unconfigured state and the value 0x01 sets configured state of the controller.</p>
<p>It is not mandatory that this configuration option is provided by a controller. If it is provided, the configuration has to happen externally using user channel operation or via vendor specific methods.</p>
<p>Setting this option and when Missing_Options returns zero, this means that the controller will switch to configured state and it can be expected that it will be announced via Index Added event.</p>
<p>Wrongly configured controllers might still cause an error when trying to power them via Set Powered command.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Rejected</b></dt> 
 
<dt><b>Not Supported</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Set Public Address (since 1.7)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0039</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Missing_Options (4 Octets)</dd>
</dl><p>This command allows configuration of public address. Since a vendor specific procedure is required, this command might not be supported by all controllers. Actually most likely only a handful embedded controllers will offer support for this command.</p>
<p>When the support for Bluetooth public address configuration is indicated in the supported options mask, then this command can be used to configure the public address.</p>
<p>It is only possible to configure the public address when the controller is powered off.</p>
<p>For an unconfigured controller and when Missing_Options returns an empty mask, this means that a Index Added event for the now fully configured controller can be expected.</p>
<p>For a fully configured controller, the current controller index will become invalid and an Unconfigured Index Removed event will be sent. Once the address has been successfully changed an Index Added event will be sent. There is no guarantee that the controller index stays the same.</p>
<p>All previous configured parameters and settings are lost when this command succeeds. The controller has to be treated as new one. Use this command for a fully configured controller only when you really know what you are doing.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Rejected</b></dt> 
 
<dt><b>Not Supported</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Start Service Discovery (since 1.8)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x003a</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>RSSI_Threshold (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>UUID_Count (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>UUID[i] (16 Octets)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Address_Type (1 Octet)</dd>
</dl><p>This command is used to start the process of discovering remote devices with a specific UUID. A Device Found event will be sent for each discovered device.</p>
<p>Possible values for the Address_Type parameter are a bit-wise or of the following bits:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Bit</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">2</td> <td>LE Random</td> </tr>
</table>
<p>By combining these e.g. the following values are possible:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x06</td> <td>LE (public &amp; random)</td> </tr> <tr> <td style="border-right-style: solid;">0x07</td> <td>BR/EDR/LE (interleaved discovery)</td> </tr>
</table>
<p>The service discovery uses active scanning for Low Energy scanning and will search for UUID in both advertising data and scan response data.</p>
<p>Found devices that have a RSSI value smaller than RSSI_Threshold are not reported via DeviceFound event. Setting a value of 127 will cause all devices to be reported.</p>
<p>The list of UUIDs identifies a logical OR. Only one of the UUIDs have to match to cause a DeviceFound event. Providing an empty list of UUIDs with Num_UUID set to 0 which means that DeviceFound events are send out for all devices above the RSSI_Threshold.</p>
<p>In case RSSI_Threshold is set to 127 and UUID_Count is 0, then this command behaves exactly the same as Start Discovery.</p>
<p>When the discovery procedure starts the Discovery event will notify this similar to Start Discovery.</p>
<p>This command can only be used when the controller is powered.</p>
<p>This command generates a Command Complete event on success or failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Busy</b></dt> 
 
<dt><b>Not Supported</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Not Powered</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Read Local Out Of Band Extended Data (since 1.9)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x003b</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>EIR_Data_Length (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>EIR_Data (0-65535 Octets)</dd>
</dl><p>This command is used to read the local Out of Band data information and provide them encoded as extended inquiry response information or advertising data.</p>
<p>Possible values for the Address_Type parameter are a bit-wise or of the following bits:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Bit</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">2</td> <td>LE Random</td> </tr>
</table>
<p>By combining these e.g. the following values are possible:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x06</td> <td>LE (public &amp; random)</td> </tr> <tr> <td style="border-right-style: solid;">0x07</td> <td>Reserved (not in use)</td> </tr>
</table>
<p>For BR/EDR controller (Address_Type 1) the returned information will contain the following information:</p> <p>Class of Device Simple Pairing Hash C-192 (optional) Simple Pairing Randomizer R-192 (optional) Simple Pairing Hash C-256 (optional) Simple Pairing Randomizer R-256 (optional) Service Class UUID (optional) Bluetooth Local Name (optional)</p><p>The Simple Pairing Hash C-256 and Simple Pairing Randomizer R-256 fields are only included when secure connections has been enabled.</p>
<p>The Device Address (BD_ADDR) is not included in the EIR_Data and needs to be taken from controller information.</p>
<p>For LE controller (Address_Type 6) the returned information will contain the following information:</p> <p>LE Bluetooth Device Address LE Role LE Secure Connections Confirmation Value (optional) LE Secure Connections Random Value (optional) Appearance (optional) Local Name (optional) Flags</p><p>The LE Secure Connections Confirmation Value and LE Secure Connections Random Value fields are only included when secure connections has been enabled.</p>
<p>The Security Manager TK Value from the Bluetooth specification can not be provided by this command. The Out Of Band information here are for asymmetric exchanges based on Diffie-Hellman key exchange. The Security Manager TK Value is a symmetric random number that has to be acquired and agreed upon differently.</p>
<p>The returned information from BR/EDR controller and LE controller types are not related to each other. Once they have been used over an Out Of Band link, a new set of information shall be requested.</p>
<p>When Secure Connections Only mode has been enabled, then the fields for Simple Pairing Hash C-192 and Simple Pairing Randomizer R-192 are not returned. Only the fields for the strong secure connections pairing are included.</p>
<p>This command can only be used when the controller is powered.</p>
<p>Values returned by this command become invalid when the controller is powered down. After each power-cycle it is required to call this command again to get updated information.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Not Supported</b></dt> 
 
<dt><b>Busy</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Not Powered</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Read Extended Controller Index List (since 1.9)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x003c</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;non-controller&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
 
<dt><b>Return Parameters</b></dt> 
<dd>Num_Controllers (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Controller_Index[i] (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Controller_Type[i] (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Controller_Bus[i] (1 Octet)</dd>
</dl><p>This command returns the list of currently known controllers. It includes configured, unconfigured and alternate controllers.</p>
<p>Controllers added or removed after calling this command can be monitored using the Extended Index Added and Extended Index Removed events.</p>
<p>The existing Index Added, Index Removed, Unconfigured Index Added and Unconfigured Index Removed are no longer sent after this command has been used at least once.</p>
<p>Instead of calling Read Controller Index List and Read Unconfigured Controller Index List, this command combines all the information and can be used to retrieve the controller list.</p>
<p>The Controller_Type parameter has these values:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>Primary Controller (BR/EDR and/or LE)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>Unconfigured Controller (BR/EDR and/or LE)</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>Alternate MAC/PHY Controller (AMP)</td> </tr>
</table>
<p>The 0x00 and 0x01 types indicate a primary BR/EDR and/or LE controller. The difference is just if they need extra configuration or if they are fully configured.</p>
<p>Controllers in configured state will be listed as 0x00 and controllers in unconfigured state will be listed as 0x01. A controller that is fully configured and supports configuration changes will be listed as 0x00.</p>
<p>Alternate MAC/PHY controllers will be listed as 0x02. They do not support the difference between configured and unconfigured state.</p>
<p>The Controller_Bus parameter has these values:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>Virtual</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>USB</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x02</td> <td>PCMCIA</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x03</td> <td>UART</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x04</td> <td>RS232</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x05</td> <td>PCI</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x06</td> <td>SDIO</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x07</td> <td>SPI</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x08</td> <td>I2C</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x09</td> <td>SMD</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0A</td> <td>VIRTIO</td> </tr> <tr> <td style="border-right-style: solid;">0x0B</td> <td>IPC</td> </tr>
</table>
<p>Controllers marked as RAW only operation are currently not listed by this command.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p> <h3>Read Advertising Features (since 1.9)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x003d</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
 
<dt><b>Return Parameters</b></dt> 
<dd>Supported_Flags (4 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Max_Adv_Data_Len (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Max_Scan_Rsp_Len (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Max_Instances (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Num_Instances (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Instance[] (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>...[]</dd>
</dl><p>This command is used to read the advertising features supported by the controller and stack.</p>
<p>With the Supported_Flags field the possible values for the Flags field in Add Advertising command provided:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Bit</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>Switch into Connectable mode</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td>Advertise as Discoverable</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">2</td> <td>Advertise as Limited Discoverable</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">3</td> <td>Add Flags field to Adv_Data</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">4</td> <td>Add TX Power field to Adv_Data</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">5 (since 1.14)</td> <td>Add Appearance field to Scan_Rsp</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">6 (since 1.14)</td> <td>Add Local Name in Scan_Rsp</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">7 (since 1.15)</td> <td>Secondary Channel with LE 1M</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">8 (since 1.15)</td> <td>Secondary Channel with LE 2M</td> </tr> <tr> <td style="border-right-style: solid;">9 (since 1.15)</td> <td>Secondary Channel with LE Coded</td> </tr>
</table>
<p>The Flags bit 0 indicates support for connectable advertising and for switching to connectable advertising independent of the connectable global setting. When this flag is not supported, then the global connectable setting determines if undirected connectable, undirected scannable or undirected non-connectable advertising is used. It also determines the use of non-resolvable random address versus identity address or resolvable private address.</p>
<p>The Flags bit 1 indicates support for advertising with discoverable mode enabled. Users of this flag will decrease the Max_Adv_Data_Len by 3 octets. In this case the advertising data flags are managed and added in front of the provided advertising data.</p>
<p>The Flags bit 2 indicates support for advertising with limited discoverable mode enabled. Users of this flag will decrease the Max_Adv_Data_Len by 3 octets. In this case the advertising data flags are managed and added in front of the provided advertising data.</p>
<p>The Flags bit 3 indicates support for automatically keeping the Flags field of the advertising data updated. Users of this flag will decrease the Max_Adv_Data_Len by 3 octets and need to keep that in mind. The Flags field will be added in front of the advertising data provided by the user. Note that with Flags bit 1 and Flags bit 2, this one will be implicitly used even if it is not marked as supported.</p>
<p>The Flags bit 4 indicates support for automatically adding the TX Power value to the advertising data. Users of this flag will decrease the Max_Adv_Data_Len by 3 octets. The TX Power field will be added at the end of the user provided advertising data. If the controller does not support TX Power information, then this bit will not be set.</p>
<p>The Flags bit 5 indicates support for automatically adding the Appearance value to the scan response data. Users of this flag will decrease the Max_Scan_Rsp_len by 4 octets. The Appearance field will be added in front of the scan response data provided by the user. If the appearance value is not supported, then this bit will not be set.</p>
<p>The Flags bit 6 indicates support for automatically adding the Local Name value to the scan response data. This flag indicates an opportunistic approach for the Local Name. If enough space in the scan response data is available, it will be added. If the space is limited a short version or no name information. The Local Name will be added at the end of the scan response data.</p>
<p>The Flags bit 7 indicates support for advertising in secondary channel in LE 1M PHY.</p>
<p>The Flags bit 8 indicates support for advertising in secondary channel in LE 2M PHY. Primary channel would be on 1M.</p>
<p>The Flags bit 9 indicates support for advertising in secondary channel in LE CODED PHY.</p>
<p>The valid range for Instance identifiers is 1-254. The value 0 is reserved for internal use and the value 255 is reserved for future extensions. However the Max_Instances value for indicating the number of supported Instances can be also 0 if the controller does not support any advertising.</p>
<p>The Max_Adv_Data_Len and Max_Scan_Rsp_Len provides extra information about the maximum length of the data fields. For now this will always return the value 31. Different flags however might decrease the actual available length in these data fields.</p>
<p>With Num_Instances and Instance array the currently occupied Instance identifiers can be retrieved.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Add Advertising (since 1.9)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x003e</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Instance (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Flags (4 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Duration (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Timeout (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Adv_Data_Len (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Scan_Rsp_Len (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Adv_Data (0-255 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Scan_Rsp (0-255 Octets)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Instance (1 Octet)</dd>
</dl><p>This command is used to configure an advertising instance that can be used to switch a Bluetooth Low Energy controller into advertising mode.</p>
<p>Added advertising information with this command will not be visible immediately if advertising is enabled via the Set Advertising command. The usage of the Set Advertising command takes precedence over this command. Instance information is stored and will be advertised once advertising via Set Advertising has been disabled.</p>
<p>The Instance identifier is a value between 1 and the number of supported instances. The value 0 is reserved.</p>
<p>With the Flags value the type of advertising is controlled and the following flags are defined:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Bit</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>Switch into Connectable mode</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td>Advertise as Discoverable</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">2</td> <td>Advertise as Limited Discoverable</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">3</td> <td>Add Flags field to Adv_Data</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">4</td> <td>Add TX Power field to Adv_Data</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">5 (since 1.14)</td> <td>Add Appearance field to Scan_Rsp</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">6 (since 1.14)</td> <td>Add Local Name in Scan_Rsp</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">7 (since 1.15)</td> <td>Secondary Channel with LE 1M</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">8 (since 1.15)</td> <td>Secondary Channel with LE 2M</td> </tr> <tr> <td style="border-right-style: solid;">9 (since 1.15)</td> <td>Secondary Channel with LE Coded</td> </tr>
</table>
<p>When the connectable flag is set, then the controller will use undirected connectable advertising. The value of the connectable setting can be overwritten this way. This is useful to switch a controller into connectable mode only for LE operation. This is similar to the mode 0x02 from the Set Advertising command.</p>
<p>When the connectable flag is not set, then the controller will use advertising based on the connectable setting. When using non-connectable or scannable advertising, the controller will be programmed with a non-resolvable random address. When the system is connectable, then the identity address or resolvable private address will be used.</p>
<p>Using the connectable flag is useful for peripheral mode support where BR/EDR (and/or LE) is controlled by Add Device. This allows making the peripheral connectable without having to interfere with the global connectable setting.</p>
<p>If Scan_Rsp_Len is zero and connectable flag is not set and the global connectable setting is off, then non-connectable advertising is used. If Scan_Rsp_Len is larger than zero and connectable flag is not set and the global advertising is off, then scannable advertising is used. This small difference is supported to provide less air traffic for devices implementing broadcaster role.</p>
<p>Secondary channel flags can be used to advertise in secondary channel with the corresponding PHYs. These flag bits are mutually exclusive and setting multiple will result in Invalid Parameter error. Choosing either LE 1M or LE 2M will result in using extended advertising on the primary channel with LE 1M and the respectively LE 1M or LE 2M on the secondary channel. Choosing LE Coded will result in using extended advertising on the primary and secondary channels with LE Coded. Choosing none of these flags will result in legacy advertising.</p>
<p>The Duration parameter configures the length of an Instance. The value is in seconds.</p>
<p>A value of 0 indicates a default value is chosen for the Duration. The default is 2 seconds.</p>
<p>If only one advertising Instance has been added, then the Duration value will be ignored. It only applies for the case where multiple Instances are configured. In that case every Instance will be available for the Duration time and after that it switches to the next one. This is a simple round-robin based approach.</p>
<p>The Timeout parameter configures the life-time of an Instance. In case the value 0 is used it indicates no expiration time. If a timeout value is provided, then the advertising Instance will be automatically removed when the timeout passes. The value for the timeout is in seconds. Powering down a controller will invalidate all advertising Instances and it is not possible to add a new Instance with a timeout when the controller is powered down.</p>
<p>When a Timeout is provided, then the Duration subtracts from the actual Timeout value of that Instance. For example an Instance with Timeout of 5 and Duration of 2 will be scheduled exactly 3 times, twice with 2 seconds and once with one second. Other Instances have no influence on the Timeout.</p>
<p>Re-adding an already existing instance (i.e. issuing the Add Advertising command with an Instance identifier of an existing instance) will update that instance's configuration.</p>
<p>An instance being added or changed while another instance is being advertised will not be visible immediately but only when the new/changed instance is being scheduled by the round robin advertising algorithm.</p>
<p>Changes to an instance that is currently being advertised will cancel that instance and switch to the next instance. The changes will be visible the next time the instance is scheduled for advertising. In case a single instance is active, this means that changes will be visible right away.</p>
<p>A pre-requisite is that LE is already enabled, otherwise this command will return a &quot;rejected&quot; response.</p>
<p>This command can be used when the controller is not powered and all settings will be programmed once powered.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Failed</b></dt> 
 
<dt><b>Rejected</b></dt> 
 
<dt><b>Not Supported</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Remove Advertising (since 1.9)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x003f</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Instance (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Instance (1 Octet)</dd>
</dl><p>This command is used to remove an advertising instance that can be used to switch a Bluetooth Low Energy controller into advertising mode.</p>
<p>When the Instance parameter is zero, then all previously added advertising Instances will be removed.</p>
<p>Removing advertising information with this command will not be visible as long as advertising is enabled via the Set Advertising command. The usage of the Set Advertising command takes precedence over this command. Changes to Instance information are stored and will be advertised once advertising via Set Advertising has been disabled.</p>
<p>Removing an instance while it is being advertised will immediately cancel the instance, even when it has been advertised less then its configured Timeout or Duration.</p>
<p>This command can be used when the controller is not powered and all settings will be programmed once powered.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Get Advertising Size Information (since 1.11)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0040</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Instance (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Flags (4 Octets)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Instance (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Flags (4 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Max_Adv_Data_Len (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Max_Scan_Rsp_Len (1 Octet)</dd>
</dl><p>The Read Advertising Features command returns the overall maximum size of advertising data and scan response data fields. That size is valid when no Flags are used. However when certain Flags are used, then the size might decrease. This command can be used to request detailed information about the maximum available size.</p>
<p>The following Flags values are defined:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>Switch into Connectable mode</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td>Advertise as Discoverable</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">2</td> <td>Advertise as Limited Discoverable</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">3</td> <td>Add Flags field to Adv_Data</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">4</td> <td>Add TX Power field to Adv_Data</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">5</td> <td>Add Appearance field to Scan_Rsp</td> </tr> <tr> <td style="border-right-style: solid;">6</td> <td>Add Local Name in Scan_Rsp</td> </tr>
</table>
<p>To get accurate information about the available size, the same Flags values should be used with the Add Advertising command.</p>
<p>The Max_Adv_Data_Len and Max_Scan_Rsp_Len fields provide information about the maximum length of the data fields for the given Flags values. When the Flags field is zero, then these fields would contain the same values as Read Advertising Features.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Start Limited Discovery (since 1.11)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0041</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Address_Type (1 Octet)</dd>
</dl><p>This command is used to start the process of discovering remote devices using the limited discovery procedure. A Device Found event will be sent for each discovered device.</p>
<p>Possible values for the Address_Type parameter are a bit-wise or of the following bits:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Bit</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">2</td> <td>LE Random</td> </tr>
</table>
<p>By combining these e.g. the following values are possible:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x06</td> <td>LE (public &amp; random)</td> </tr> <tr> <td style="border-right-style: solid;">0x07</td> <td>BR/EDR/LE (interleaved discovery)</td> </tr>
</table>
<p>The limited discovery uses active scanning for Low Energy scanning and will search for devices with the limited discoverability flag configured. On BR/EDR it uses LIAC and filters on the limited discoverability flag of the class of device.</p>
<p>When the discovery procedure starts the Discovery event will notify this similar to Start Discovery.</p>
<p>This command can only be used when the controller is powered.</p>
<p>This command generates a Command Complete event on success or failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Busy</b></dt> 
 
<dt><b>Not Supported</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Not Powered</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Read Extended Controller Information (since 1.14)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0042</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
 
<dt><b>Return Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Bluetooth_Version (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Manufacturer (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Supported_Settings (4 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Current_Settings (4 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>EIR_Data_Length (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>EIR_Data (0-65535 Octets)</dd>
</dl><p>This command is used to retrieve the current state and basic information of a controller. It is typically used right after getting the response to the Read Controller Index List command or an Index Added event (or its extended counterparts).</p>
<p>The Address parameter describes the controllers public address and it can be expected that it is set. However in case of single mode Low Energy only controllers it can be 00:00:00:00:00:00. To power on the controller in this case, it is required to configure a static address using Set Static Address command first.</p>
<p>If the public address is set, then it will be used as identity address for the controller. If no public address is available, then the configured static address will be used as identity address.</p>
<p>In the case of a dual-mode controller with public address that is configured as Low Energy only device (BR/EDR switched off), the static address is used when set and public address otherwise.</p>
<p>Current_Settings and Supported_Settings is a bitmask with currently the following available bits:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Bit</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>Powered</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td>Connectable</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">2</td> <td>Fast Connectable</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">3</td> <td>Discoverable</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">4</td> <td>Bondable</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">5</td> <td>Link Level Security (Sec. mode 3)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">6</td> <td>Secure Simple Pairing</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">7</td> <td>Basic Rate/Enhanced Data Rate</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">8</td> <td>High Speed</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">9</td> <td>Low Energy</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">10</td> <td>Advertising</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">11</td> <td>Secure Connections</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">12</td> <td>Debug Keys</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">13</td> <td>Privacy</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">14</td> <td>Controller Configuration</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">15</td> <td>Static Address</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">16</td> <td>PHY Configuration</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">17</td> <td>Wideband Speech</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">18</td> <td>Connected Isochronous Stream - Central</td> </tr> <tr> <td style="border-right-style: solid;">19</td> <td>Connected Isochronous Stream - Peripheral</td> </tr>
</table>
<p>The EIR_Data field contains information about class of device, local name and other values. Not all of them might be present. For example a Low Energy only device does not contain class of device information.</p>
<p>When any of the values in the EIR_Data field changes, the event Extended Controller Information Changed will be used to inform clients about the updated information.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Set Appearance (since 1.14)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0043</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Appearance (2 Octets)</dd> 
<dt><b>Return Parameters</b></dt> 

</dl><p>This command is used to set the appearance value of a controller.</p>
<p>This command can be used when the controller is not powered and all settings will be programmed once powered.</p>
<p>The value of appearance will be remembered when switching the controller off and back on again. So the appearance only have to be set once when a new controller is found and will stay until removed.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>This command is only available for LE capable controllers.</p>
<p>It will return Not Supported otherwise.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Not Supported</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Get PHY Configuration (since 1.15)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0044</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
 
<dt><b>Return Parameters</b></dt> 
<dd>Supported_PHYs (4 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Configurable_PHYs (4 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Selected_PHYs (4 Octet)</dd>
</dl><p>The PHYs parameters are a bitmask with currently the following available bits:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Bit</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>BR 1M 1-Slot</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td>BR 1M 3-Slot</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">2</td> <td>BR 1M 5-Slot</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">3</td> <td>EDR 2M 1-Slot</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">4</td> <td>EDR 2M 3-Slot</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">5</td> <td>EDR 2M 5-Slot</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">6</td> <td>ERDR 3M 1-Slot</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">7</td> <td>EDR 3M 3-Slot</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">8</td> <td>EDR 3M 5-Slot</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">9</td> <td>LE 1M TX</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">10</td> <td>LE 1M RX</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">11</td> <td>LE 2M TX</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">12</td> <td>LE 2M RX</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">13</td> <td>LE Coded TX</td> </tr> <tr> <td style="border-right-style: solid;">14</td> <td>LE Coded RX</td> </tr>
</table>
<p>If BR/EDR is supported, then BR 1M 1-Slot is supported by default and can also not be deselected. If LE is supported, then LE 1M TX and LE 1M RX are supported by default.</p>
<p>Disabling BR/EDR completely or respectively LE has no impact on the PHY configuration. It is remembered over power cycles.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Set PHY Configuration (since 1.15)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0045</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Selected_PHYs (4 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 

</dl><p>This command is used to set the default PHY to the controller.</p>
<p>This will be stored and used for all the subsequent scanning and connection initiation.</p>
<p>The list of supported PHYs can be retrieved via the Get PHY Configuration command. Selecting unsupported or deselecting default PHYs will result in an Invalid Parameter error.</p>
<p>This can be called at any point to change the Selected PHYs.</p>
<p>Refer Get PHY Configuration command for PHYs parameter.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Load Blocked Keys (since 1.15)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0046</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Key_Count (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Key_Type[] (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Value[] (16 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>...[]</dd> 
<dt><b>Return Parameters</b></dt> 

</dl><p>This command is used to feed the kernel a list of keys that are known to be vulnerable.</p>
<p>If the pairing procedure produces any of these keys, they will be silently dropped and any attempt to enable encryption rejected.</p>
<p>Currently defined Key_Type values are:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>Link Key (BR/EDR)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>Long Term Key (LE)</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>Identity Resolving Key (LE)</td> </tr>
</table>
<p>This command can be used when the controller is not powered.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Set Wideband Speech (since 1.16)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0047</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Wideband_Speech (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Current_Settings (4 Octets)</dd>
</dl><p>This command is used to enable/disable Wideband Speech support for a controller. The allowed values for the Wideband_Speech command parameter are 0x00 and 0x01. All other values will return Invalid Parameters.</p>
<p>The value 0x00 disables Wideband Speech, the value 0x01 enables Wideband Speech.</p>
<p>This command is only available for BR/EDR capable controllers and require controller specific support.</p>
<p>This command can be used when the controller is not powered and all settings will be programmed once powered.</p>
<p>In case the controller does not support Wideband Speech the command will fail regardless with Not Supported error.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Busy</b></dt> 
 
<dt><b>Not Supported</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Read Controller Capabilities (since 1.17)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0048</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
 
<dt><b>Return Parameters</b></dt> 
<dd>Capabilities_Data_Length (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Capabilities_Data[] (0-65535 Octets)</dd>
</dl><p>This command is used to retrieve the supported capabilities by the controller or the host stack.</p>
<p>The Capabilities_Data_Length and Capabilities_Data parameters provide a list of security settings, features and information. It uses the same format as EIR_Data, but with the namespace defined here.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Data Type</td> <td>Name</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>Flags</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x02</td> <td>Max Encryption Key Size (BR/EDR)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x03</td> <td>Max Encryption Key Size (LE)</td> </tr> <tr> <td style="border-right-style: solid;">0x04</td> <td>Supported Tx Power (LE)</td> </tr>
</table>
<p>Flags (data type 0x01)</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Bit</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>Remote public key validation (BR/EDR)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td>Remote public key validation (LE)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">2</td> <td>Encryption key size enforcement (BR/EDR)</td> </tr> <tr> <td style="border-right-style: solid;">3</td> <td>Encryption key size enforcement (LE)</td> </tr>
</table>
<p>Max Encryption Key Size (data types 0x02 and 0x03)</p> <p>When the field is present, then it provides 1 Octet value indicating the max encryption key size. If the field is not present, then it is unknown what the max encryption key size of the controller or host is in use.</p><p>Supported LE Tx Power (data type 0x04)</p> <p>When present, this 2-octet field provides the min and max LE Tx power supported by the controller, respectively, as reported by the LE Read Transmit Power HCI command. If this field is not available, it indicates that the LE Read Transmit Power HCI command was not available.</p><p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Read Experimental Features Information (since 1.17)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0049</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt; or &lt;non-controller&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
 
<dt><b>Return Parameters</b></dt> 
<dd>Feature_Count (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>UUID[] (16 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Flags[] (4 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>...[]</dd>
</dl><p>This command is used to retrieve the supported experimental features by the host stack.</p>
<p>The UUID values are not defined here. They can change over time and are on purpose not stable. Features that mature will be removed at some point. The mapping of feature UUID to the actual functionality of a given feature is out of scope here.</p>
<p>The following bits are defined for the Flags parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Bit</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>Feature active</td> </tr> <tr> <td style="border-right-style: solid;">1</td> <td>Causes change in supported settings</td> </tr>
</table>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Set Experimental Feature (since 1.17)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x004a</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt; or &lt;non-controller&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>UUID (16 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Action (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>UUID (16 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Flags (4 Octets)</dd>
</dl><p>This command is used to change the setting of an experimental feature of the host stack.</p>
<p>The UUID value must be a supported value returned from the Read Experimental Features Information command.</p>
<p>The Action parameter is UUID specific, but in most cases it will be just a simple on/off toggle with these values:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Bit</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>Disable feature</td> </tr> <tr> <td style="border-right-style: solid;">0x01</td> <td>Enable feature</td> </tr>
</table>
<p>It depends on the feature if the command can be used when the controller is powered up. See Flags parameter of Read Experimental Features Information command for details if the controller has to be powered down first.</p>
<p>The following bits are defined for the Flags return parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Bit</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>Feature active</td> </tr> <tr> <td style="border-right-style: solid;">1</td> <td>Supported settings changed</td> </tr>
</table>
<p>When a feature causes the change of supported settings, then it is a good idea to re-read the controller information.</p>
<p>When the UUID parameter is an empty UUID (16 x 0x00), then all experimental features will be deactivated.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Not Powered</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Read Default System Configuration (since 1.18)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x004b</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
 
<dt><b>Return Parameters</b></dt> 
<dd>Parameter_Type[] (2 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Value_Length[] (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Value (0-255[] Octets)</dd> 
<dt><b>...</b></dt> 
<dd>...[]</dd>
</dl><p>This command is used to read a list of default controller parameters.</p>
<p>Currently defined Parameter_Type values are:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0000</td> <td>BR/EDR Page Scan Type</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0001</td> <td>BR/EDR Page Scan Interval</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0002</td> <td>BR/EDR Page Scan Window</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0003</td> <td>BR/EDR Inquiry Scan Type</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0004</td> <td>BR/EDR Inquiry Scan Interval</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0005</td> <td>BR/EDR Inquiry Scan Window</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0006</td> <td>BR/EDR Link Supervision Timeout</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0007</td> <td>BR/EDR Page Timeout</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0008</td> <td>BR/EDR Min Sniff Interval</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0009</td> <td>BR/EDR Max Sniff Interval</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x000a</td> <td>LE Advertisement Min Interval</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x000b</td> <td>LE Advertisement Max Interval</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x000c</td> <td>LE Multi Advertisement Rotation Interval</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x000d</td> <td>LE Scanning Interval for auto connect</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x000e</td> <td>LE Scanning Window for auto connect</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x000f</td> <td>LE Scanning Interval for wake scenarios</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0010</td> <td>LE Scanning Window for wake scenarios</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0011</td> <td>LE Scanning Interval for discovery</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0012</td> <td>LE Scanning Window for discovery</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0013</td> <td>LE Scanning Interval for adv monitoring</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0014</td> <td>LE Scanning Window for adv monitoring</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0015</td> <td>LE Scanning Interval for connect</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0016</td> <td>LE Scanning Window for connect</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0017</td> <td>LE Min Connection Interval</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0018</td> <td>LE Max Connection Interval</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0019</td> <td>LE Connection Latency</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x001a</td> <td>LE Connection Supervision Timeout</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x001b</td> <td>LE Autoconnect Timeout</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x001d</td> <td>LE Allow List Scanning Duration for adv monitoring</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x001e</td> <td>LE No Filter Scanning Duration for adv monitoring</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x001f</td> <td>LE Enable Interleave Scan for adv monitoring</td> </tr> <tr> <td style="border-right-style: solid;">0x0020</td> <td>BR/EDR Connection Idle Timeout</td> </tr>
</table>
<p>This command can be used at any time and will return a list of supported default parameters as well as their current value.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Set Default System Configuration (since 1.18)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x004c</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Parameter_Type[] (2 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Value_Length[] (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Value[] (0-255 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>...[]</dd> 
<dt><b>Return Parameters</b></dt> 

</dl><p>This command is used to set a list of default controller parameters.</p>
<p>See Read Default System Configuration command for list of supported Parameter_Type values.</p>
<p>This command can be used when the controller is not powered and all supported parameters will be programmed once powered.</p>
<p>When providing unsupported values or invalid values, no parameter value will be changed and all values discarded.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Rejected</b></dt> 
 
<dt><b>Not Supported</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Read Default Runtime Configuration (since 1.18)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x004d</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
 
<dt><b>Return Parameters</b></dt> 
<dd>Parameter_Type[] (2 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Value_Length[] (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Value[] (0-255 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>...[]</dd>
</dl><p>This command is used to read a list of default runtime parameters.</p>
<p>Currently no Parameter_Type values are defined and an empty list will be returned.</p>
<p>This command can be used at any time and will return a list of supported default parameters as well as their current value.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Set Default Runtime Configuration (since 1.18)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x004e</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Parameter_Type[] (2 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Value_Length[] (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Value[] (0-255 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>...[]</dd> 
<dt><b>Return Parameters</b></dt> 

</dl><p>This command is used to set a list of default runtime parameters.</p>
<p>See Read Default Runtime Configuration command for list of supported Parameter_Type values.</p>
<p>This command can be used at any time and will change the runtime default. Changes however will not apply to existing connections or currently active operations.</p>
<p>When providing unsupported values or invalid values, no parameter value will be changed and all values discarded.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Rejected</b></dt> 
 
<dt><b>Not Supported</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Get Device Flags (since 1.18)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x004f</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Supported_Flags (4 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Current_Flags (4 Octets)</dd>
</dl><p>This command is used to retrieve additional flags and settings for devices that are added via Add Device command.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>The Flags parameters are a bitmask with currently the following available bits:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Bit</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>Remote Wakeup enabled</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td>Device Privacy Mode enabled</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">2</td> <td>Address Resolution enabled</td> </tr> <tr> <td style="border-right-style: solid;">3</td> <td>PAST enabled</td> </tr>
</table>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Set Device Flags (since 1.18)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0050</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Current_Flags (4 Octets)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd>
</dl><p>This command is used to configure additional flags and settings for devices that are added via Add Device command.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>The list of supported Flags can be retrieved via the Get Device Flags or Device Flags Changed command. Selecting unsupported flags will result in an Invalid Parameter error;</p>
<p>Refer to the Get Device Flags command for a detailed description of the Flags parameters.</p>
<p>This command can be used when the controller is not powered and all settings will be programmed once powered.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Invalid Index</b></dt> 

</dl><h3>Read Advertisement Monitor Features (since 1.18)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0051</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
 
<dt><b>Return Parameters</b></dt> 
<dd>Supported_Features (4 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Enabled_Features (4 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Max_Num_Handles (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Max_Num_Patterns (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Num_Handles (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Handle[] (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>...[]</dd>
</dl><p>This command is used to read the advertisement monitor features supported by the controller and stack. Supported_Features lists all related features supported by the controller while Enabled_Features lists the ones currently used by the kernel.</p>
<p>Supported_Features and Enabled_Features are bitmasks with currently the following available bits:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Bit</td> <td>Description</td> </tr> <tr> <td style="border-right-style: solid;">0</td> <td>Advertisement content monitoring based on patterns with logic OR.</td> </tr>
</table>
<p>Max_Num_Handles indicates the maximum number of supported advertisement monitors. Note that the actual number of supported ones might be less depending on the limitation of the controller.</p>
<p>Max_Num_Pattern indicates the maximum number of supported patterns in an advertisement patterns monitor. Note that the actual number of supported ones might be less depending on the limitation of the controller.</p>
<p>Num_Handles indicates the number of added advertisement monitors, and it is followed by a list of handles.</p>
<p>This command can be used when the controller is not powered.</p> <h3>Add Advertisement Patterns Monitor (since 1.18)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0052</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Pattern_Count (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>AD_Type[] (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Offset[] (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Length[] (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Value[] (31 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>...[]</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Monitor_Handle (2 Octets)</dd>
</dl><p>This command is used to add an advertisement monitor whose filtering conditions are patterns. The kernel will trigger scanning if there is at least one monitor added. If the controller supports advertisement filtering, the kernel would offload the content filtering to the controller in order to reduce power consumption; otherwise the kernel ignores the content of the monitor. Note that if the there are more than one patterns, OR logic would applied among patterns during filtering. In other words, any advertisement matching at least one pattern in a given monitor would be considered as a match.</p>
<p>A pattern contains the following fields:</p> <dl> 
<dt><b>AD_Data_Type</b></dt> 
<dd>Advertising Data Type. The possible values are defined in Core</dd> 
<dt><b>...</b></dt> 
<dd>Specification Supplement.</dd> 
<dt><b>Offset</b></dt> 
<dd>The start index where pattern matching shall be performed with</dd> 
<dt><b>...</b></dt> 
<dd>in the AD data.</dd> 
<dt><b>Length</b></dt> 
<dd>The length of the pattern value in bytes.</dd> 
<dt><b>Value</b></dt> 
<dd>The value of the pattern in bytes.</dd>
</dl><p>Here is an example of a pattern.</p> 
<pre>{
        0x16, // Service Data - 16-bit UUID
        0x02, // Skip the UUID part.
        0x04, // Length of the value
        {0x11, 0x22, 0x33, 0x44},
}
</pre>
<p>This command can be used when the controller is not powered and all settings will be programmed once powered.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Failed</b></dt> 
 
<dt><b>Busy</b></dt> 
 
<dt><b>No Resources</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 

</dl><h3>Remove Advertisement Monitor (since 1.18)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0053</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Monitor_Handle (2 Octets)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Monitor_Handle (2 Octets)</dd>
</dl><p>This command is used to remove advertisement monitor(s). The kernel would remove the monitor(s) with Monitor_Handle and update the LE scanning.</p>
<p>When the Monitor_Handle is set to zero, then all previously added handles will be removed.</p>
<p>Removing a monitor while it is being added will be ignored.</p>
<p>This command can be used when the controller is not powered and all settings will be programmed once powered.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Failed</b></dt> 
 
<dt><b>Busy</b></dt> 

</dl><h3>Add Extended Advertising Parameters (since 1.19)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0054</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Instance (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Flags (4 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Duration (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Timeout (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>MinInterval (4 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>MaxInterval (4 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>TxPower (1 Octet)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Instance (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>TxPower (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>MaxAdvDataLen (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>MaxScanRspLen (1 Octet)</dd>
</dl><p>This command is used to configure the parameters for Bluetooth Low Energy advertising instance. This command is expected to be followed by an Add Extended Advertising Data command to complete and enable the advertising instance.</p>
<p>Added advertising information with this command will not be visible immediately if advertising is enabled via the Set Advertising command. The usage of the Set Advertising command takes precedence over this command. Instance information is stored and will be advertised once advertising via Set Advertising has been disabled.</p>
<p>The Instance identifier is a value between 1 and the number of supported instances. The value 0 is reserved.</p>
<p>With the Flags value the type of advertising is controlled and the following flags are defined:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Bit</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>Switch into Connectable mode</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td>Advertise as Discoverable</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">2</td> <td>Advertise as Limited Discoverable</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">3</td> <td>Add Flags field to Adv_Data</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">4</td> <td>Add TX Power field to Adv_Data</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">5</td> <td>Add Appearance field to Scan_Rsp</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">6</td> <td>Add Local Name in Scan_Rsp</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">7</td> <td>Secondary Channel with LE 1M</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">8</td> <td>Secondary Channel with LE 2M</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">9</td> <td>Secondary Channel with LE Coded</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">10</td> <td>Indicate tx power can be specified</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">11</td> <td>Indicate HW supports the advertising offload</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">12</td> <td>The Duration parameter should be used</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">13</td> <td>The Timeout parameter should be used</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">14</td> <td>The Interval parameters should be used</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">15</td> <td>The Tx Power parameter should be used</td> </tr> <tr> <td style="border-right-style: solid;">16</td> <td>The advertisement will contain a scan response</td> </tr>
</table>
<p>When the connectable flag is set, then the controller will use undirected connectable advertising. The value of the connectable setting can be overwritten this way. This is useful to switch a controller into connectable mode only for LE operation. This is similar to the mode 0x02 from the Set Advertising command.</p>
<p>When the connectable flag is not set, then the controller will use advertising based on the connectable setting. When using non-connectable or scannable advertising, the controller will be programmed with a non-resolvable random address. When the system is connectable, then the identity address or resolvable private address will be used.</p>
<p>Using the connectable flag is useful for peripheral mode support where BR/EDR (and/or LE) is controlled by Add Device. This allows making the peripheral connectable without having to interfere with the global connectable setting.</p>
<p>Secondary channel flags can be used to advertise in secondary channel with the corresponding PHYs. These flag bits are mutually exclusive and setting multiple will result in Invalid Parameter error. Choosing either LE 1M or LE 2M will result in using extended advertising on the primary channel with LE 1M and the respectively LE 1M or LE 2M on the secondary channel. Choosing LE Coded will result in using extended advertising on the primary and secondary channels with LE Coded. Choosing none of these flags will result in legacy advertising.</p>
<p>To allow future parameters to be optionally extended in this structure, the flags member has been used to specify which of the structure fields were purposefully set by the caller. Unspecified parameters will be given sensible defaults by the kernel before the advertisement is registered.</p>
<p>The Duration parameter configures the length of an Instance. The value is in seconds. The default is 2 seconds.</p>
<p>If only one advertising Instance has been added, then the Duration value will be ignored. It only applies for the case where multiple Instances are configured. In that case every Instance will be available for the Duration time and after that it switches to the next one. This is a simple round-robin based approach.</p>
<p>The Timeout parameter configures the life-time of an Instance. In case the value 0 is used it indicates no expiration time. If a timeout value is provided, then the advertising Instance will be automatically removed when the timeout passes. The value for the timeout is in seconds. Powering down a controller will invalidate all advertising Instances and it is not possible to add a new Instance with a timeout when the controller is powered down.</p>
<p>When a Timeout is provided, then the Duration subtracts from the actual Timeout value of that Instance. For example an Instance with Timeout of 5 and Duration of 2 will be scheduled exactly 3 times, twice with 2 seconds and once with one second. Other Instances have no influence on the Timeout.</p>
<p>MinInterval and MaxInterval define the minimum and maximum advertising intervals, with units as number of .625ms advertising slots. The Max interval is expected to be greater than or equal to the Min interval, and both must have values in the range [0x000020, 0xFFFFFF]. If either condition is not met, the registration will fail.</p>
<p>The provided Tx Power parameter will only be used if the controller supports it, which can be determined by the presence of the CanSetTxPower member of the Read Advertising Features command.</p>
<p>The acceptable range for requested Tx Power is defined in the spec (Version 5.2 | Vol 4, Part E, page 2585) to be [-127, +20] dBm, and the controller will select a power value up to the requested one. The transmission power selected by the controller is not guaranteed to match the requested one, so the reply will contain the power chosen by the controller. If the requested Tx Power is outside the valid range, the registration will fail.</p>
<p>When flag bit 16 is enabled, it indicates that the subsequent request to set advertising data will contain a scan response, and that the parameters should set a PDU type that is scannable.</p>
<p>Re-adding an already existing instance (i.e. issuing the Add Extended Advertising Parameters command with an Instance identifier of an existing instance) will update that instance's configuration. In this case where no new instance is added, no Advertising Added event will be generated. However, if the update of the instance fails, the instance will be removed, and an Advertising Removed event will be generated.</p>
<p>An instance being added or changed while another instance is being advertised will not be visible immediately but only when the new/changed instance is being scheduled by the round robin advertising algorithm.</p>
<p>Changes to an instance that is currently being advertised will cancel that instance and switch to the next instance. The changes will be visible the next time the instance is scheduled for advertising. In case a single instance is active, this means that changes will be visible right away.</p>
<p>The MaxAdvDataLen return parameter indicates how large the data payload can be in the subsequent Add Extended Advertising Data Command, as it accounts for the data required for the selected flags. Similarly, the MaxScanRspLen return parameter indicates how large the scan response can be.</p>
<p>LE must already be enabled, and the controller must be powered, otherwise a &quot;rejected&quot; status will be returned.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Failed</b></dt> 
 
<dt><b>Rejected</b></dt> 
 
<dt><b>Not Supported</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Busy</b></dt> 

</dl><h3>Add Extended Advertising Data (since 1.19)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0055</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Instance (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Advertising Data Length (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Scan Response Length (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Advertising Data (0-255 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Scan Response (0-255 Octets)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Instance (1 Octet)</dd>
</dl><p>The Add Extended Advertising Data command is used to update the advertising data of an existing advertising instance known to the kernel. It is expected to be called after an Add Extended Advertising Parameters command, as part of the advertisement registration process.</p>
<p>If extended advertising is available, this call will initiate HCI commands to set the instance's advertising data, set scan response data, and then enable the instance. If extended advertising is unavailable, the advertising instance structure maintained in kernel will have its advertising data and scan response updated, and the instance will either be scheduled immediately or left in the queue for later advertisement as part of round-robin advertisement rotation in software.</p>
<p>If Scan_Rsp_Len is zero and the flags defined in Add Extended Advertising Parameters command do not have connectable flag set and the global connectable setting is off, then non-connectable advertising is used. If Scan_Rsp_Len is larger than zero and connectable flag is not set and the global advertising is off, then scannable advertising is used. This small difference is supported to provide less air traffic for devices implementing broadcaster role.</p>
<p>If the Instance provided does not match a known instance, or if the provided advertising data or scan response are in an unrecognized format, an &quot;Invalid Parameters&quot; status will be returned.</p>
<p>If a &quot;Set LE&quot; or Advertising command is still in progress, a &quot;Busy&quot; status will be returned.</p>
<p>If the controller is not powered, a &quot;rejected&quot; status will be returned.</p>
<p>This command generates a Command Complete event on success or a Command Status event on failure.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Failed</b></dt> 
 
<dt><b>Rejected</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 
 
<dt><b>Busy</b></dt> 

</dl><h3>Add Advertisement Patterns Monitor With RSSI Threshold (since 1.20)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0056</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>High_Threshold (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>High_Threshold_Timer (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Low_Threshold (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Low_Threshold_Timer (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Sampling_Period (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Pattern_Count (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>AD_Type[] (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Offset[] (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Length[] (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Value[] (31 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>...[]</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Monitor_Handle (2 Octets)</dd>
</dl><p>This command is essentially the same as Add Advertisement Patterns Monitor Command (0x0052), but with an additional RSSI parameters. As such, if the kernel supports advertisement filtering, then the advertisement data will be filtered in accordance with the set RSSI parameters. Otherwise, it would behave exactly the same as the Add Advertisement Patterns Monitor Command.</p>
<p>Devices would be considered &quot;in-range&quot; if the RSSI of the received adv packets are greater than High_Threshold dBm for High_Threshold_Timer seconds. Similarly, devices would be considered lost if no received adv have RSSI greater than Low_Threshold dBm for Low_Threshold_Timer seconds. Only adv packets of &quot;in-range&quot; device would be propagated.</p>
<p>The meaning of Sampling_Period is as follows:</p> <dl> 
<dt><b>0x00</b></dt> 
<dd>All adv packets from &quot;in-range&quot; devices would be propagated.</dd> 
<dt><b>0xFF</b></dt> 
<dd>Only the first adv data of &quot;in-range&quot; devices would be</dd> 
<dt><b>...</b></dt> 
<dd>propagated. If the device becomes lost, then the first data when</dd> 
<dt><b>...</b></dt> 
<dd>it is found again will also be propagated.</dd> 
<dt><b>other</b></dt> 
<dd>Advertisement data would be grouped into 100ms * N time period. Data in the same group will only be reported once, with the RSSI value being averaged out.</dd>
</dl><p>Possible errors:</p> <dl> 
<dt><b>Failed</b></dt> 
 
<dt><b>Busy</b></dt> 
 
<dt><b>No Resources</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 

</dl><h3>Set Mesh Receiver (since 1.21)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0057</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Enable (1 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Window (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Period (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Num AD Types (1 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>AD Types[]</dd>
</dl><p>This command Enables or Disables Mesh Receiving. When enabled passive scanning remains enabled for this controller.</p>
<p>The Window/Period values are used to set the Scan Parameters when no other scanning is being done.</p>
<p>Num AD Types and AD Types parameter, filter Advertising and Scan responses by AD type. Responses that do not contain at least one of the requested AD types will be ignored. Otherwise they will be delivered with the Mesh Device Found event.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Failed</b></dt> 
 
<dt><b>No Resources</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 

</dl><h3>Read Mesh Features (since 1.21)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0058</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
 
<dt><b>Return Parameters</b></dt> 
<dd>Index (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Max Handles (1 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Used Handles (1 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Handle[]</dd>
</dl><p>This command is used to both verify that Outbound Mesh packet support is enabled, and to indicate the number of packets that can and are simultaneously queued.</p>
<p>Index identifies the HCI Controller that this information is valid for.</p>
<p>Max Handles indicates the maximum number of packets that may be queued.</p>
<p>Used Handles indicates the number of packets awaiting transmission.</p>
<p>Handle is an array of the currently outstanding packets.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Failed</b></dt> 
 
<dt><b>No Resources</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 

</dl><h3>Transmit Mesh Packet (since 1.21)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x0059</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Addr (6 octets)</dd> 
<dt><b>...</b></dt> 
<dd>Addr Type (1 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Instant (8 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Delay (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Count (1 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Data Length (1 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Data[] (variable)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Handle (1 Octets)</dd>
</dl><p>This command sends a Mesh Packet as a NONCONN LE Advertisement.</p>
<p>The Addr + Addr Type parameters specify the address to use in the outbound advertising packet. If BD_ADDR_ANY and LE_RANDOM is set, the kernel will create a single use non-resolvable address.</p>
<p>The Instant parameter is used in combination with the Delay parameter, to finely time the sending of the Advertising packet. It should be set to the Instant value tag of a received incoming Mesh Device Found Event. It is only useful in POLL-RESPONSE situations where a response must be sent within a negotiated time window. The value of the Instant parameter should not be interpreted by the host, and only has meaning to the controller.</p>
<p>The Delay parameter, if 0x0000, will cause the packet to be sent at the earliest opportunity. If non-Zero, and the controller supports delayed delivery, the Instant and Delay parameters will be used to delay the outbound packet. While the Instant is not defined, the Delay is specified in milliseconds.</p>
<p>The Count parameter must be sent to a non-Zero value indicating the number of times this packet will be sent before transmission completes. If the Delay parameter is non-Zero, then Count must be 1 only.</p>
<p>The Data parameter is an octet array of the AD Type and Mesh Packet.</p>
<p>This command will return immediately, and if it succeeds, will generate a Mesh Packet Transmission Complete event when after the packet has been sent.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Failed</b></dt> 
 
<dt><b>Busy</b></dt> 
 
<dt><b>No Resources</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 

</dl><h3>Cancel Transmit Mesh Packet (since 1.21)</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x005A</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Handle (1 Octets)</dd>
</dl><p>This command may be used to cancel an outbound transmission request.</p>
<p>The Handle parameter is the returned handle from a successful Transmit Mesh Packet request. If Zero is specified as the handle, all outstanding send requests are canceled.</p>
<p>For each mesh packet canceled, the Mesh Packet Transmission Complete event will be generated, regardless of whether the packet was sent successfully.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Failed</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 

</dl><h3>Send HCI command and wait for event</h3> <dl> 
<dt><b>Command Code</b></dt> 
<dd>0x005B</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Command Parameters</b></dt> 
<dd>Opcode (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Event (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Timeout (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Parameter Length (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Parameter[] (variable)</dd> 
<dt><b>Return Parameters</b></dt> 
<dd>Response (1-variable Octets)</dd>
</dl><p>This command may be used to send a HCI command and wait for an (optional) event.</p>
<p>The HCI command is specified by the Opcode, any arbitrary is supported including vendor commands, but contrary to the like of Raw/User channel it is run as an HCI command send by the kernel since it uses its command synchronization thus it is possible to wait for a specific event as a response.</p>
<p>Setting event to 0x00 will cause the command to wait for either HCI Command Status or HCI Command Complete.</p>
<p>Timeout is specified in seconds, setting it to 0 will cause the default timeout to be used.</p>
<p>Possible errors:</p> <dl> 
<dt><b>Failed</b></dt> 
 
<dt><b>Invalid Parameters</b></dt> 

</dl><h3>Events</h3> <h3>Command Complete</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x0001</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt; or &lt;non-controller&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Command_Opcode (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Status (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Return_Parameters[] (variable)</dd>
</dl><p>This event is an indication that a command has completed. The fixed set of parameters includes the opcode to identify the command that completed as well as a status value to indicate success or failure. The rest of the parameters are command specific and documented in the section for each command separately.</p> <h3>Command Status</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x0002</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt; or &lt;non-controller&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Command_Opcode (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Status (1 Octet)</dd>
</dl><p>The command status event is used to indicate an early status for a pending command. In the case that the status indicates failure (anything else except success status) this also means that the command has finished executing.</p> <h3>Controller Error</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x0003</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Error_Code (1 Octet)</dd>
</dl><p>This event maps straight to the HCI Hardware Error event and is used to indicate something wrong with the controller hardware.</p> <h3>Index Added</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x0004</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 

</dl><p>This event indicates that a new controller has been added to the system. It is usually followed by a Read Controller Information command.</p>
<p>Once the Read Extended Controller Index List command has been used at least once, the Extended Index Added event will be send instead of this one.</p> <h3>Index Removed</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x0005</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 

</dl><p>This event indicates that a controller has been removed from the system.</p>
<p>Once the Read Extended Controller Index List command has been used at least once, the Extended Index Removed event will be send instead of this one.</p> <h3>New Settings</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x0006</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Current_Settings (4 Octets)</dd>
</dl><p>This event indicates that one or more of the settings for a controller has changed.</p> <h3>Class Of Device Changed</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x0007</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Class_Of_Device (3 Octets)</dd>
</dl><p>This event indicates that the Class of Device value for the controller has changed. When the controller is powered off the Class of Device value will always be reported as zero.</p> <h3>Local Name Changed</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x0008</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Name (249 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Short_Name (11 Octets)</dd>
</dl><p>This event indicates that the local name of the controller has changed.</p> <h3>New Link Key</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x0009</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Store_Hint (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Key_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Value (16 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>PIN_Length (1 Octet)</dd>
</dl><p>This event indicates that a new link key has been generated for a remote device.</p>
<p>The Store_Hint parameter indicates whether the host is expected to store the key persistently or not (e.g. this would not be set if the authentication requirement was &quot;No Bonding&quot;).</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td>Reserved (not in use)</td> </tr> <tr> <td style="border-right-style: solid;">2</td> <td>Reserved (not in use)</td> </tr>
</table>
<p>Public and random LE addresses are not valid and will be rejected.</p>
<p>Currently defined Key_Type values are:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>Combination key</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>Local Unit key</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x02</td> <td>Remote Unit key</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x03</td> <td>Debug Combination key</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x04</td> <td>Unauthenticated Combination key from P-192</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x05</td> <td>Authenticated Combination key from P-192</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x06</td> <td>Changed Combination key</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x07</td> <td>Unauthenticated Combination key from P-256</td> </tr> <tr> <td style="border-right-style: solid;">0x08</td> <td>Authenticated Combination key from P-256</td> </tr>
</table>
<p>Receiving this event indicates that a pairing procedure has been completed.</p> <h3>New Long Term Key</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x000A</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Store_Hint (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Key_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Central (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Encryption Size (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Enc. Diversifier (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Random Number (8 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Value (16 Octets)</dd>
</dl><p>This event indicates that a new long term key has been generated for a remote device.</p>
<p>The Store_Hint parameter indicates whether the host is expected to store the key persistently or not (e.g. this would not be set if the authentication requirement was &quot;No Bonding&quot;).</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>Reserved (not in use)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">2</td> <td>LE Random</td> </tr>
</table>
<p>The provided Address and Address_Type are the identity of a device. So either its public address or static random address.</p>
<p>For unresolvable random addresses and resolvable random addresses without identity information and identity resolving key, the Store_Hint will be set to not store the long term key.</p>
<p>Currently defined Key_Type values are:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>Unauthenticated legacy key</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>Authenticated legacy key</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x02</td> <td>Unauthenticated key from P-256</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x03</td> <td>Authenticated key from P-256</td> </tr> <tr> <td style="border-right-style: solid;">0x04</td> <td>Debug key from P-256</td> </tr>
</table>
<p>Receiving this event indicates that a pairing procedure has been completed.</p> <h3>Device Connected</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x000B</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Flags (4 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>EIR_Data_Length (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>EIR_Data (0-65535 Octets)</dd>
</dl><p>This event indicates that a successful baseband connection has been created to the remote device.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">2</td> <td>LE Random</td> </tr>
</table>
<p>For devices using resolvable random addresses with a known identity resolving key, the Address and Address_Type will contain the identity information.</p>
<p>It is possible that devices get connected via its resolvable random address and after New Identity Resolving Key event start using its identity.</p>
<p>The following bits are defined for the Flags parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>Reserved (not in use)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td>Legacy Pairing</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">2</td> <td>Reserved (not in use)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">3</td> <td>Initiated Connection</td> </tr> <tr> <td style="border-right-style: solid;">4</td> <td>Reserved (not in use)</td> </tr>
</table> <h3>Device Disconnected</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x000C</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Reason (1 Octet)</dd>
</dl><p>This event indicates that the baseband connection was lost to a remote device.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>For devices using resolvable random addresses with a known identity resolving key, the Address and Address_Type will contain the identity information.</p>
<p>Possible values for the Reason parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>Unspecified</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>Connection timeout</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x02</td> <td>Connection terminated by local host</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x03</td> <td>Connection terminated by remote host</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x04</td> <td>Connection terminated due to authentication failure</td> </tr> <tr> <td style="border-right-style: solid;">0x05</td> <td>Connection terminated by local host for suspend</td> </tr>
</table>
<p>Note that the local/remote distinction just determines which side terminated the low-level connection, regardless of the disconnection of the higher-level profiles.</p>
<p>This can sometimes be misleading and thus must be used with care. For example, some hardware combinations would report a locally initiated disconnection even if the user turned Bluetooth off in the remote side.</p> <h3>Connect Failed</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x000D</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Status (1 Octet)</dd>
</dl><p>This event indicates that a connection attempt failed to a remote device.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>For devices using resolvable random addresses with a known identity resolving key, the Address and Address_Type will contain the identity information.</p> <h3>PIN Code Request</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x000E</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Secure (1 Octet)</dd>
</dl><p>This event is used to request a PIN Code reply from user space. The reply should either be returned using the PIN Code Reply or the PIN Code Negative Reply command.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table> <dl> 
<dt><b>Secure</b></dt> 
<dd>0x01 secure PIN code required 0x00 secure PIN code not required</dd>
</dl><h3>User Confirmation Request</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x000F</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Confirm_Hint (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Value (4 Octets)</dd>
</dl><p>This event is used to request a user confirmation request from user space.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>If the Confirm_Hint parameter value is 0x01 this means that a simple &quot;Yes/No&quot; confirmation should be presented to the user instead of a full numerical confirmation (in which case the parameter value will be 0x00).</p>
<p>User space should respond to this command either using the User Confirmation Reply or the User Confirmation Negative Reply command.</p> <h3>User Passkey Request</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x0010</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd>
</dl><p>This event is used to request a passkey from user space. The response to this event should either be the User Passkey Reply command or the User Passkey Negative Reply command.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table> <h3>Authentication Failed</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x0011</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Status (1 Octet)</dd>
</dl><p>This event indicates that there was an authentication failure with a remote device.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table> <h3>Device Found</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x0012</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>RSSI (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Flags (4 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>EIR_Data_Length (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>EIR_Data (0-65535 Octets)</dd>
</dl><p>This event indicates that a device was found during device discovery.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>The following bits are defined for the Flags parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Bit</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>Confirm name</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td>Legacy Pairing</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">2</td> <td>Not Connectable</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">3</td> <td>Reserved (not in use)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">4</td> <td>Name Request Failed</td> </tr> <tr> <td style="border-right-style: solid;">5</td> <td>Scan Response</td> </tr>
</table>
<p>For the RSSI field a value of 127 indicates that the RSSI is not available. That can happen with Bluetooth 1.1 and earlier controllers or with bad radio conditions.</p>
<p>The Confirm name flag indicates that the kernel wants to know whether user space knows the name for this device or not. If this flag is set user space should respond to it using the Confirm Name command.</p>
<p>The Legacy Pairing flag indicates that Legacy Pairing is likely to occur when pairing with this device. An application could use this information to optimize the pairing process by locally pre-generating a PIN code and thereby eliminate the risk of local input timeout when pairing. Note that there is a risk of false-positives for this flag so user space should be able to handle getting something else as a PIN Request when pairing.</p>
<p>The Not Connectable flag indicates that the device will not accept any connections. This can be indicated by Low Energy devices that are in broadcaster role.</p>
<p>The Name Request Failed flag indicates that name resolving procedure has ended with failure for this device. The user space should use this information to determine when is a good time to retry the name resolving procedure.</p> <h3>Discovering</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x0013</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Discovering (1 Octet)</dd>
</dl><p>This event indicates that the controller has started discovering devices. This discovering state can come and go multiple times between a Start Discovery and a Stop Discovery commands.</p>
<p>The Start Service Discovery command will also trigger this event.</p>
<p>The valid values for the Discovering parameter are 0x01 (enabled) and 0x00 (disabled).</p> <h3>Device Blocked</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x0014</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd>
</dl><p>This event indicates that a device has been blocked using the Block Device command.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>The event will only be sent to Management sockets other than the one through which the command was sent.</p> <h3>Device Unblocked</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x0015</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd>
</dl><p>This event indicates that a device has been unblocked using the Unblock Device command.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>The event will only be sent to Management sockets other than the one through which the command was sent.</p> <h3>Device Unpaired</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x0016</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd>
</dl><p>This event indicates that a device has been unpaired (i.e. all its keys have been removed from the kernel) using the Unpair Device command.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>For devices using resolvable random addresses with a known identity resolving key, the event parameters will contain the identity. After receiving this event, the device will become essentially private again.</p>
<p>The event will only be sent to Management sockets other than the one through which the Unpair Device command was sent.</p> <h3>Passkey Notify</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x0017</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Passkey (4 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Entered (1 Octet)</dd>
</dl><p>This event is used to request passkey notification to the user. Unlike the other authentication events it does not need responding to using any Management command.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>The Passkey parameter indicates the passkey to be shown to the user whereas the Entered parameter indicates how many characters the user has entered on the remote side.</p> <h3>New Identity Resolving Key (since 1.5)</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x0018</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Store_Hint (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Random_Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Value (16 Octets)</dd>
</dl><p>This event indicates that a new identity resolving key has been generated for a remote device.</p>
<p>The Store_Hint parameter indicates whether the host is expected to store the key persistently or not.</p>
<p>The Random_Address provides the resolvable random address that was resolved into an identity. A value of 00:00:00:00:00:00 indicates that the identity resolving key was provided for a public address or static random address.</p>
<p>Once this event has been send for a resolvable random address, all further events mapping this device will send out using the identity address information.</p>
<p>This event also indicates that now the identity address should be used for commands instead of the resolvable random address.</p>
<p>It is possible that some devices allow discovering via its identity address, but after pairing using resolvable private address only. In such a case Store_Hint will be 0x00 and the Random_Address will indicate 00:00:00:00:00:00. For these devices, the Privacy Characteristic of the remote GATT database should be consulted to decide if the identity resolving key must be stored persistently or not.</p>
<p>Devices using Set Privacy command with the option 0x02 would be such type of device.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>Reserved (not in use)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">2</td> <td>LE Random</td> </tr>
</table>
<p>The provided Address and Address_Type are the identity of a device. So either its public address or static random address.</p> <h3>New Signature Resolving Key (since 1.5)</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x0019</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Store_Hint (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Value (16 Octets)</dd>
</dl><p>This event indicates that a new signature resolving key has been generated for either the central or peripheral device.</p>
<p>The Store_Hint parameter indicates whether the host is expected to store the key persistently or not.</p>
<p>The Type parameter has the following possible values:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>Unauthenticated local CSRK</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>Unauthenticated remote CSRK</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x02</td> <td>Authenticated local CSRK</td> </tr> <tr> <td style="border-right-style: solid;">0x03</td> <td>Authenticated remote CSRK</td> </tr>
</table>
<p>The local keys are used for signing data to be sent to the remote device, whereas the remote keys are used to verify signatures received from the remote device.</p>
<p>The local signature resolving key will be generated with each pairing request. Only after receiving this event with the Type indicating a local key is it possible to use ATT Signed Write procedures.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>Reserved (not in use)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>The provided Address and Address_Type are the identity of a device. So either its public address or static random address.</p> <h3>Device Added (since 1.7)</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x001a</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Action (1 Octet)</dd>
</dl><p>This event indicates that a device has been added using the Add Device command.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>The event will only be sent to management sockets other than the one through which the command was sent.</p> <h3>Device Removed (since 1.7)</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x001b</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd>
</dl><p>This event indicates that a device has been removed using the Remove Device command.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>The event will only be sent to management sockets other than the one through which the command was sent.</p> <h3>New Connection Parameter (since 1.7)</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x001c</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Store_Hint (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Min_Connection_Interval (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Max_Connection_Interval (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Connection_Latency (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Supervision_Timeout (2 Octets)</dd>
</dl><p>This event indicates a new set of connection parameters from a peripheral device.</p>
<p>The Store_Hint parameter indicates whether the host is expected to store this information persistently or not.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>Reserved (not in use)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>The Min_Connection_Interval, Max_Connection_Interval, Connection_Latency and Supervision_Timeout parameters are encoded as described in Core 4.1 spec, Vol 2, 7.7.65.3.</p> <h3>Unconfigured Index Added (since 1.7)</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x001d</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 

</dl><p>This event indicates that a new unconfigured controller has been added to the system. It is usually followed by a Read Controller Configuration Information command.</p>
<p>Only when a controller requires further configuration, it will be announced with this event. If it supports configuration, but does not require it, then an Index Added event will be used.</p>
<p>Once the Read Extended Controller Index List command has been used at least once, the Extended Index Added event will be send instead of this one.</p> <h3>Unconfigured Index Removed (since 1.7)</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x001e</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 

</dl><p>This event indicates that an unconfigured controller has been removed from the system.</p>
<p>Once the Read Extended Controller Index List command has been used at least once, the Extended Index Removed event will be send instead of this one.</p> <h3>New Configuration Options (since 1.7)</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x001f</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Missing_Options (4 Octets)</dd>
</dl><p>This event indicates that one or more of the options for the controller configuration has changed.</p> <h3>Extended Index Added (since 1.9)</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x0020</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Controller_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Controller_Bus (1 Octet)</dd>
</dl><p>This event indicates that a new controller index has been added to the system.</p>
<p>This event will only be used after Read Extended Controller Index List has been used at least once. If it has not been used, then Index Added and Unconfigured Index Added are sent instead.</p> <h3>Extended Index Removed (since 1.9)</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x0021</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Controller_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Controller_Bus (1 Octet)</dd>
</dl><p>This event indicates that an existing controller index has been removed from the system.</p>
<p>This event will only be used after Read Extended Controller Index List has been used at least once. If it has not been used, then Index Removed and Unconfigured Index Removed are sent instead.</p> <h3>Local Out Of Band Extended Data Updated (since 1.9)</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x0022</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>EIR_Data_Length (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>EIR_Data (0-65535 Octets)</dd>
</dl><p>This event is used when the Read Local Out Of Band Extended Data command has been used and some other user requested a new set of local out-of-band data. This allows for the original caller to adjust the data.</p>
<p>Possible values for the Address_Type parameter are a bit-wise or of the following bits:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Bit</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">2</td> <td>LE Random</td> </tr>
</table>
<p>By combining these e.g. the following values are possible:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x06</td> <td>LE (public &amp; random)</td> </tr> <tr> <td style="border-right-style: solid;">0x07</td> <td>Reserved (not in use)</td> </tr>
</table>
<p>The value for EIR_Data_Length and content for EIR_Data is the same as described in Read Local Out Of Band Extended Data command.</p>
<p>When LE Privacy is used and LE Secure Connections out-of-band data has been requested, then this event will be emitted every time the Resolvable Private Address (RPA) gets changed. The new RPA will be included in the EIR_Data.</p>
<p>The event will only be sent to management sockets other than the one through which the command was sent. It will additionally also only be sent to sockets that have used the command at least once.</p> <h3>Advertising Added (since 1.9)</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x0023</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Instance (1 Octet)</dd>
</dl><p>This event indicates that an advertising instance has been added using the Add Advertising command.</p>
<p>The event will only be sent to management sockets other than the one through which the command was sent.</p> <h3>Advertising Removed (since 1.9)</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x0024</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Instance (1 Octet)</dd>
</dl><p>This event indicates that an advertising instance has been removed using the Remove Advertising command.</p>
<p>The event will only be sent to management sockets other than the one through which the command was sent.</p> <h3>Extended Controller Information Changed (since 1.14)</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x0025</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>EIR_Data_Length (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>EIR_Data (0-65535 Octets)</dd>
</dl><p>This event indicates that controller information has been updated and new values are used. This includes the local name, class of device, device id and LE address information.</p>
<p>This event will only be used after Read Extended Controller Information command has been used at least once. If it has not been used the legacy events are used.</p>
<p>The event will only be sent to management sockets other than the one through which the change was triggered.</p> <h3>PHY Configuration Changed (since 1.14)</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x0026</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Selected_PHYs (4 Octets)</dd>
</dl><p>This event indicates that default PHYs have been updated.</p>
<p>This event will only be used after Set PHY Configuration command has been used at least once.</p>
<p>The event will only be sent to management sockets other than the one through which the change was triggered.</p>
<p>Refer Get PHY Configuration command for PHYs parameter.</p> <h3>Experimental Feature Changed (since 1.17)</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x0027</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>UUID (16 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Flags (4 Octets)</dd>
</dl><p>This event indicates that the status of an experimental feature has been changed.</p>
<p>The event will only be sent to management sockets other than the one through which the change was triggered.</p>
<p>Refer to Set Experimental Feature command for the Flags parameter.</p> <h3>Default System Configuration Changed (since 1.18)</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x0028</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Parameter_Type[] (2 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Value_Length[] (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Value[] (0-255 Octets)</dd>
</dl><p>This event indicates the change of default system parameter values.</p>
<p>The event will only be sent to management sockets other than the one through which the change was triggered. In addition it will only be sent to sockets that have issues the Read Default System Configuration command.</p>
<p>Refer to Read Default System configuration command for the supported Parameter_Type values.</p> <h3>Default Runtime Configuration Changed (since 1.18)</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x0029</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Parameter_Type[] (2 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Value_Length[] (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Value[] (0-255 Octets)</dd>
</dl><p>This event indicates the change of default runtime parameter values.</p>
<p>The event will only be sent to management sockets other than the one through which the change was triggered. In addition it will only be sent to sockets that have issues the Read Default Runtime Configuration command.</p>
<p>Refer to Read Default Runtime configuration command for the supported Parameter_Type values.</p> <h3>Device Flags Changed (since 1.18)</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x002a</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Supported_Flags (4 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Current_Flags (4 Octets)</dd>
</dl><p>This event indicates that the device flags have been changed via the Set Device Flags command or that a new device has been added via the Add Device command. In the latter case it is send right after the Device Added event.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>The event will only be sent to management sockets other than the one through which the command was sent.</p>
<p>In case this event is triggered by Add Device then it is sent to all management sockets.</p> <h3>Advertisement Monitor Added (since 1.18)</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x002b</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Monitor_Handle (2 Octets)</dd>
</dl><p>This event indicates that an advertisement monitor has been added using the Add Advertisement Patterns Monitor command.</p>
<p>The event will only be sent to management sockets other than the one through which the command was sent.</p> <h3>Advertisement Monitor Removed (since 1.18)</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x002c</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Monitor_Handle (2 Octets)</dd>
</dl><p>This event indicates that an advertisement monitor has been removed using the Remove Advertisement Monitor command.</p>
<p>The event will only be sent to management sockets other than the one through which the command was sent.</p> <h3>Controller Suspend (since 1.18)</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x002d</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller_id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Suspend_State (1 octet)</dd>
</dl><p>This event indicates that the controller is suspended for host suspend.</p>
<p>Possible values for the Suspend_State parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>Running (not disconnected)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>Disconnected and not scanning</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>Page scanning and/or passive scanning.</td> </tr>
</table>
<p>The value 0x00 is used for the running state and may be sent if the controller could not be configured to suspend properly.</p>
<p>This event will be sent to all management sockets.</p> <h3>Controller Resume (since 1.18)</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x002e</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller_id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Wake_Reason (1 octet)</dd> 
<dt><b>...</b></dt> 
<dd>Address (6 octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 octet)</dd>
</dl><p>This event indicates that the controller has resumed from suspend.</p>
<p>Possible values for the Wake_Reason parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>Resume from non-Bluetooth wake source</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>Wake due to unexpected event</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>Remote wake due to peer device connection</td> </tr>
</table>
<p>Currently, we expect that only peer reconnections should wake us from the suspended state. Any other events that occurred while the system should have been suspended results in wake due to unexpected event.</p>
<p>If the Wake_Reason is Remote wake due to connection, the address of the peer device that caused the event will be shared in Address and Address_Type. Otherwise, Address and Address_Type will both be zero.</p>
<p>This event will be sent to all management sockets.</p> <h3>Advertisement Monitor Device Found (since 1.18)</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x002f</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller_id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Monitor_Handle (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>RSSI (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Flags (4 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>AD_Data_Length (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>AD_Data (0-65535 Octets)</dd>
</dl><p>This event indicates that the controller has started tracking a device matching an Advertisement Monitor with handle Monitor_Handle.</p>
<p>Monitor_Handle 0 indicates that we are not active scanning and this is a subsequent advertisement report for already matched Advertisement Monitor or the controller offloading support is not available so need to report all advertisements for software based filtering.</p>
<p>The address of the device being tracked will be shared in Address and Address_Type.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">0x02</td> <td>LE Random</td> </tr>
</table>
<p>For the RSSI field a value of 127 indicates that the RSSI is not available. That can happen with Bluetooth 1.1 and earlier controllers or with bad radio conditions.</p>
<p>This event will be sent to all management sockets.</p> <h3>Advertisement Monitor Device Lost (since 1.18)</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x0030</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller_id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Monitor_Handle (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd>
</dl><p>This event indicates that the controller has stopped tracking a device that was being tracked by an Advertisement Monitor with the handle Monitor_Handle.</p>
<p>The address of the device being tracked will be shared in Address and Address_Type.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>Reserved (not in use)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">2</td> <td>LE Random</td> </tr>
</table>
<p>This event will be sent to all management sockets.</p> <h3>Mesh Device Found (since 1.21)</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x0031</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller_id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Address (6 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Address_Type (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>RSSI (1 Octet)</dd> 
<dt><b>...</b></dt> 
<dd>Instant (8 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>Flags (4 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>AD_Data_Length (2 Octets)</dd> 
<dt><b>...</b></dt> 
<dd>AD_Data (0-65535 Octets)</dd>
</dl><p>This event indicates that the controller has received an Advertisement or Scan Result containing an AD Type matching the Mesh scan set.</p>
<p>The address of the sending device is returned, and must be a valid LE Address_Type.</p>
<p>Possible values for the Address_Type parameter:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>Reserved (not in use)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td>LE Public</td> </tr> <tr> <td style="border-right-style: solid;">2</td> <td>LE Random</td> </tr>
</table>
<p>The RSSI field is a signed octet, and is the RSSI reported by the receiving controller.</p>
<p>The Instant field is 64 bit value that represents the instant in time the packet was received. It's value is not intended to be interpreted by the host, and is only useful if the host wants to make a timed response to the received packet (i.e. a Poll/Response).</p>
<p>AD_Length and AD_Data contains the Info structure of Advertising and Scan rsults. To receive this event, AD filters must be requested with the Set Mesh Receiver command, specifying which AD Types to return. All AD structures will be received in this event if any of the filtered AD Types are present.</p>
<p>This event will be sent to all management sockets.</p> <h3>Mesh Packet Transmit Complete (since 1.21)</h3> <dl> 
<dt><b>Event Code</b></dt> 
<dd>0x0032</dd> 
<dt><b>Controller Index</b></dt> 
<dd>&lt;controller_id&gt;</dd> 
<dt><b>Event Parameters</b></dt> 
<dd>Handle (1 Octets)</dd>
</dl><p>This event indicates that a requested outbound Mesh packet has completed and no longer occupies a transmit slot.</p>
<p>This event will be sent to all management sockets.</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>
