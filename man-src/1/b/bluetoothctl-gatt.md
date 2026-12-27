---
title: "bluetoothctl-gatt(1)"
name: "bluetoothctl-gatt"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bluetoothctl-gatt/"
description: "bluetoothctl-gatt – Generic Attribute Submenu"
---

<p>bluetoothctl-gatt - Generic Attribute Submenu</p> <h2>SYNOPSIS</h2>
<p>bluetoothctl [--options] [gatt.commands]</p><p>This submenu interacts with GATT services, characteristics, and descriptors using the org.bluez.GattService(5), org.bluez.GattCharacteristic(5), org.bluez.GattDescriptor(5), and org.bluez.GattManager(5) interfaces.</p><h2>Generic Attribute Commands</h2> <h3>list-attributes</h3>
<p>Lists the attributes of either the local device or a remote device, encompassing services, characteristics, and handles. This command provides a comprehensive overview of the available Bluetooth attributes, which can be further interacted with using other commands.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; list-attributes [dev/local]</b></dd> 
<dt><b>[dev/local]</b></dt> 
<dd>Device MAC address, object path, or &quot;local&quot; to list locally registered attributes (optional, lists all if omitted)</dd> 
<dt><b>Example List attributes for specific service</b></dt> 
<dd> <pre><b>&gt; list-attributes /org/bluez/hci0/dev_00_11_22_33_44_55/service001a</b></pre>  </dd> 
<dt><b>Example List attributes for specific characteristic</b></dt> 
<dd> <pre><b>&gt; list-attributes /org/bluez/hci0/dev_00_11_22_33_44_55/service001a/char001c</b></pre>  </dd> 
<dt><b>Example List attributes for service on different device</b></dt> 
<dd> <pre><b>&gt; list-attributes /org/bluez/hci0/dev_AA_BB_CC_DD_EE_FF/service0020</b></pre>  </dd> 
<dt><b>Example List all Generic Access service attributes</b></dt> 
<dd> <pre><b>&gt; list-attributes 0x1800</b></pre>  </dd> 
<dt><b>Example List all Battery Service attributes</b></dt> 
<dd> <pre><b>&gt; list-attributes 0x180F</b></pre>  </dd> 
<dt><b>Example List all Device Name characteristic attributes</b></dt> 
<dd> <pre><b>&gt; list-attributes 0x2A00</b></pre>  </dd> 
<dt><b>Example List attributes using full UUID</b></dt> 
<dd> <pre><b>&gt; list-attributes 00001801-0000-1000-8000-00805f9b34fb</b></pre>  </dd> 
<dt><b>Example List attributes for custom service UUID</b></dt> 
<dd> <pre><b>&gt; list-attributes 12345678-1234-5678-9abc-123456789abc</b></pre>  </dd>
</dl><h3>select-attribute</h3>
<p>Selects a specific attribute on either the local or remote device for subsequent operations. Before you can read or write to an attribute, you must select it with this command. This establishes a context for many other commands (read, write, notify, etc.), specifying the attribute they should operate on.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; select-attribute &lt;attribute/UUID/local&gt; [attribute/UUID]</b></dd> 
<dt><b>&lt;attribute/UUID/local&gt;</b></dt> 
<dd>GATT attribute path, UUID, or &quot;local&quot; to select from local attributes</dd> 
<dt><b>[attribute/UUID]</b></dt> 
<dd>Additional attribute path or UUID when using &quot;local&quot; (optional)</dd> 
<dt><b>Example Select specific characteristic</b></dt> 
<dd> <pre><b>&gt; select-attribute /org/bluez/hci0/dev_00_11_22_33_44_55/service001a/char001c</b></pre>  </dd> 
<dt><b>Example Select specific descriptor</b></dt> 
<dd> <pre><b>&gt; select-attribute /org/bluez/hci0/dev_00_11_22_33_44_55/service0020/char0022/desc0024</b></pre>  </dd> 
<dt><b>Example Select service on different device</b></dt> 
<dd> <pre><b>&gt; select-attribute /org/bluez/hci0/dev_AA_BB_CC_DD_EE_FF/service001a</b></pre>  </dd> 
<dt><b>Example Select Device Name characteristic</b></dt> 
<dd> <pre><b>&gt; select-attribute 0x2A00</b></pre>  </dd> 
<dt><b>Example Select Battery Level characteristic</b></dt> 
<dd> <pre><b>&gt; select-attribute 0x2A19</b></pre>  </dd> 
<dt><b>Example Select Client Characteristic Configuration descriptor</b></dt> 
<dd> <pre><b>&gt; select-attribute 0x2902</b></pre>  </dd> 
<dt><b>Example Select Temperature characteristic using full UUID</b></dt> 
<dd> <pre><b>&gt; select-attribute 00002a6e-0000-1000-8000-00805f9b34fb</b></pre>  </dd> 
<dt><b>Example Select custom characteristic</b></dt> 
<dd> <pre><b>&gt; select-attribute 12345678-1234-5678-9abc-123456789abc</b></pre>  </dd>
</dl><h3>attribute-info</h3>
<p>Displays detailed information about an attribute. If no attribute or UUID is specified, it shows information about the currently selected attribute. This command is useful for understanding the properties and capabilities of an attribute.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; attribute-info [attribute/UUID]</b></dd> 
<dt><b>[attribute/UUID]</b></dt> 
<dd>GATT attribute path or UUID to get info for (optional, uses current if omitted)</dd> 
<dt><b>Example Show information for currently selected attribute</b></dt> 
<dd> <pre><b>&gt; attribute-info</b></pre>  </dd> 
<dt><b>Example Show info for specific characteristic</b></dt> 
<dd> <pre><b>&gt; attribute-info /org/bluez/hci0/dev_00_11_22_33_44_55/service001a/char001c</b></pre>  </dd> 
<dt><b>Example Show info for Battery Level characteristic</b></dt> 
<dd> <pre><b>&gt; attribute-info 0x2A19</b></pre>  </dd> 
<dt><b>Example Show info for Device Name characteristic</b></dt> 
<dd> <pre><b>&gt; attribute-info 0x2A00</b></pre>  </dd> 
<dt><b>Example Show info for Temperature characteristic</b></dt> 
<dd> <pre><b>&gt; attribute-info 00002a6e-0000-1000-8000-00805f9b34fb</b></pre>  </dd>
</dl><h3>read</h3>
<p>Reads the value of an attribute. Requires that an attribute be selected beforehand with select-attribute. The optional offset parameter can be used for attributes that allow partial reads.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; read [offset]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.GattCharacteristic(5)</b> method <b>ReadValue</b></dd> 
<dt><b>[offset]</b></dt> 
<dd>Byte offset to start reading from (optional, defaults to 0)</dd> 
<dt><b>Example Read attribute value from offset 0</b></dt> 
<dd> <pre><b>&gt; read</b></pre>  </dd> 
<dt><b>Example Read attribute value from offset 0 (explicit)</b></dt> 
<dd> <pre><b>&gt; read 0</b></pre>  </dd> 
<dt><b>Example Read attribute value starting from offset 4</b></dt> 
<dd> <pre><b>&gt; read 4</b></pre>  </dd> 
<dt><b>Example Read attribute value starting from offset 10</b></dt> 
<dd> <pre><b>&gt; read 10</b></pre>  </dd> 
<dt><b>Example Read attribute value starting from offset 16</b></dt> 
<dd> <pre><b>&gt; read 16</b></pre>  </dd>
</dl><h3>write</h3>
<p>Writes a value to an attribute. This command necessitates that an attribute be selected in advance using select-attribute. Data must be provided in hexadecimal format. Optional offset and type parameters can accommodate specific write requirements.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; write &lt;data=&quot;xx xx ...&quot;&gt; [offset] [type]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.GattCharacteristic(5)</b> method <b>WriteValue</b></dd> 
<dt><b>&lt;xx xx ...&gt;</b></dt> 
<dd>Hexadecimal data bytes to write to the attribute</dd> 
<dt><b>[offset]</b></dt> 
<dd>Byte offset to start writing at (optional, defaults to 0)</dd> 
<dt><b>[type]</b></dt> 
<dd>Write type - request, command, or reliable (optional, defaults to request)</dd> 
<dt><b>Example Write &quot;Hello&quot; to attribute (ASCII bytes)</b></dt> 
<dd> <pre><b>&gt; write &quot;48 65 6C 6C 6F&quot;</b></pre>  </dd> 
<dt><b>Example Write binary data to attribute</b></dt> 
<dd> <pre><b>&gt; write &quot;01 02 03 04&quot;</b></pre>  </dd> 
<dt><b>Example Write single byte value</b></dt> 
<dd> <pre><b>&gt; write &quot;FF&quot;</b></pre>  </dd> 
<dt><b>Example Write 2 bytes starting at offset 4</b></dt> 
<dd> <pre><b>&gt; write &quot;01 02&quot; 4</b></pre>  </dd> 
<dt><b>Example Write with write request (default)</b></dt> 
<dd> <pre><b>&gt; write &quot;48 65 6C 6C 6F&quot; 0 request</b></pre>  </dd> 
<dt><b>Example Write with write command (no response)</b></dt> 
<dd> <pre><b>&gt; write &quot;01 02 03&quot; 0 command</b></pre>  </dd> 
<dt><b>Example Write with reliable write</b></dt> 
<dd> <pre><b>&gt; write &quot;FF EE DD&quot; 0 reliable</b></pre>  </dd>
</dl><h3>acquire-write</h3>
<p>Acquires a Write file descriptor for a previously selected attribute. This is useful for applications that need a file descriptor to perform write operations.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; acquire-write</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.GattCharacteristic(5)</b> method <b>AcquireWrite</b></dd> 
<dt><b>Example Acquire write file descriptor for current attribute</b></dt> 
<dd> <pre><b>&gt; acquire-write</b></pre>  </dd>
</dl><h3>release-write</h3>
<p>Releases the Write file descriptor acquired with acquire-write. This command is necessary to clean up resources after you're done with the write operation.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; release-write</b></dd> 
<dt><b>Example Release write file descriptor for current attribute</b></dt> 
<dd> <pre><b>&gt; release-write</b></pre>  </dd>
</dl><h3>acquire-notify</h3>
<p>Acquires a Notify file descriptor for a previously selected attribute. This enables applications to listen for notifications on attribute value changes.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; acquire-notify</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.GattCharacteristic(5)</b> method <b>AcquireNotify</b></dd> 
<dt><b>Example Acquire notify file descriptor for current attribute</b></dt> 
<dd> <pre><b>&gt; acquire-notify</b></pre>  </dd>
</dl><h3>release-notify</h3>
<p>Releases the Notify file descriptor obtained with acquire-notify. Ensures resources are freed once notification listening is no longer needed.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; release-notify</b></dd> 
<dt><b>Example Release notify file descriptor for current attribute</b></dt> 
<dd> <pre><b>&gt; release-notify</b></pre>  </dd>
</dl><h3>notify</h3>
<p>Enables or disables notifications for attribute value changes. Before this command can be used, the relevant attribute must be selected. This command allows applications to be notified of attribute changes without polling.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; notify &lt;on/off&gt;</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.GattCharacteristic(5)</b> methods <b>StartNotify</b>, <b>StopNotify</b></dd> 
<dt><b>&lt;on/off&gt;</b></dt> 
<dd>Enable or disable notifications for the current attribute</dd> 
<dt><b>Example Enable notifications for current attribute</b></dt> 
<dd> <pre><b>&gt; notify on</b></pre>  </dd> 
<dt><b>Example Disable notifications for current attribute</b></dt> 
<dd> <pre><b>&gt; notify off</b></pre>  </dd>
</dl><h3>clone</h3>
<p>Creates a clone of a device or attribute. This can be useful for creating a backup or working with a copy for testing purposes.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; clone [dev/attribute/UUID]</b></dd> 
<dt><b>[dev/attribute/UUID]</b></dt> 
<dd>Device MAC address, attribute path, or UUID to clone (optional, clones current if omitted)</dd> 
<dt><b>Example Clone entire device GATT database</b></dt> 
<dd> <pre><b>&gt; clone 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Clone another device</b></dt> 
<dd> <pre><b>&gt; clone AA:BB:CC:DD:EE:FF</b></pre>  </dd> 
<dt><b>Example Clone specific service</b></dt> 
<dd> <pre><b>&gt; clone /org/bluez/hci0/dev_00_11_22_33_44_55/service001a</b></pre>  </dd> 
<dt><b>Example Clone specific characteristic</b></dt> 
<dd> <pre><b>&gt; clone /org/bluez/hci0/dev_00_11_22_33_44_55/service001a/char001c</b></pre>  </dd> 
<dt><b>Example Clone Generic Access service</b></dt> 
<dd> <pre><b>&gt; clone 0x1800</b></pre>  </dd> 
<dt><b>Example Clone Battery Service</b></dt> 
<dd> <pre><b>&gt; clone 0x180F</b></pre>  </dd> 
<dt><b>Example Clone Battery Level characteristic</b></dt> 
<dd> <pre><b>&gt; clone 0x2A19</b></pre>  </dd>
</dl><h3>register-application</h3>
<p>Registers a new application with the Bluetooth system, allowing for the management of services, characteristics, and descriptors under this application.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; register-application [UUID ...]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.GattManager(5)</b> method <b>RegisterApplication</b></dd> 
<dt><b>[UUID ...]</b></dt> 
<dd>Optional list of service UUIDs to register with the application</dd> 
<dt><b>Example Register GATT application without specific UUIDs</b></dt> 
<dd> <pre><b>&gt; register-application</b></pre>  </dd> 
<dt><b>Example Register application with Battery Service</b></dt> 
<dd> <pre><b>&gt; register-application 0x180F</b></pre>  </dd> 
<dt><b>Example Register with Generic Access and Battery Service</b></dt> 
<dd> <pre><b>&gt; register-application 0x1800 0x180F</b></pre>  </dd> 
<dt><b>Example Register application with custom service UUID</b></dt> 
<dd> <pre><b>&gt; register-application 12345678-1234-5678-9abc-123456789abc</b></pre>  </dd> 
<dt><b>Example Register with multiple standard services</b></dt> 
<dd> <pre><b>&gt; register-application 0x1800 0x180F 0x180A</b></pre>  </dd>
</dl><h3>unregister-application</h3>
<p>Removes a previously registered application from the Bluetooth system.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; unregister-application</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.GattManager(5)</b> method <b>UnregisterApplication</b></dd> 
<dt><b>Example Unregister current GATT application</b></dt> 
<dd> <pre><b>&gt; unregister-application</b></pre>  </dd>
</dl><h3>register-service</h3>
<p>Adds a new service under a registered application. This command is crucial for defining new services that devices can offer.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; register-service &lt;UUID&gt; [handle]</b></dd> 
<dt><b>&lt;UUID&gt;</b></dt> 
<dd>Service UUID to register (16-bit, 32-bit, or 128-bit format)</dd> 
<dt><b>[handle]</b></dt> 
<dd>Specific attribute handle to assign (optional, auto-assigned if omitted)</dd> 
<dt><b>Example Register Generic Access service (auto handle)</b></dt> 
<dd> <pre><b>&gt; register-service 0x1800</b></pre>  </dd> 
<dt><b>Example Register Battery Service (auto handle)</b></dt> 
<dd> <pre><b>&gt; register-service 0x180F</b></pre>  </dd> 
<dt><b>Example Register Device Information service (auto handle)</b></dt> 
<dd> <pre><b>&gt; register-service 0x180A</b></pre>  </dd> 
<dt><b>Example Register Generic Access service at handle 1</b></dt> 
<dd> <pre><b>&gt; register-service 0x1800 0x0001</b></pre>  </dd> 
<dt><b>Example Register Battery Service at handle 16</b></dt> 
<dd> <pre><b>&gt; register-service 0x180F 0x0010</b></pre>  </dd> 
<dt><b>Example Register Device Info service at handle 32</b></dt> 
<dd> <pre><b>&gt; register-service 0x180A 0x0020</b></pre>  </dd> 
<dt><b>Example Register custom service (auto handle)</b></dt> 
<dd> <pre><b>&gt; register-service 12345678-1234-5678-9abc-123456789abc</b></pre>  </dd> 
<dt><b>Example Register custom service at specific handle</b></dt> 
<dd> <pre><b>&gt; register-service 12345678-1234-5678-9abc-123456789abc 0x0050</b></pre>  </dd>
</dl><h3>unregister-service</h3>
<p>Removes a service from a registered application, effectively ceasing its availability.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; unregister-service &lt;UUID/object&gt;</b></dd> 
<dt><b>&lt;UUID/object&gt;</b></dt> 
<dd>Service UUID or object path of the service to unregister</dd> 
<dt><b>Example Unregister Generic Access service</b></dt> 
<dd> <pre><b>&gt; unregister-service 0x1800</b></pre>  </dd> 
<dt><b>Example Unregister Battery Service</b></dt> 
<dd> <pre><b>&gt; unregister-service 0x180F</b></pre>  </dd> 
<dt><b>Example Unregister custom service</b></dt> 
<dd> <pre><b>&gt; unregister-service 12345678-1234-5678-9abc-123456789abc</b></pre>  </dd> 
<dt><b>Example Unregister service by object path</b></dt> 
<dd> <pre><b>&gt; unregister-service /org/bluez/example/service0</b></pre>  </dd> 
<dt><b>Example Unregister another service</b></dt> 
<dd> <pre><b>&gt; unregister-service /org/bluez/example/service1</b></pre>  </dd>
</dl><h3>register-includes</h3>
<p>Marks a service as included within another service, allowing for service hierarchies and complex service structures.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; register-includes &lt;UUID&gt; [handle]</b></dd> 
<dt><b>&lt;UUID&gt;</b></dt> 
<dd>Service UUID to register as included service</dd> 
<dt><b>[handle]</b></dt> 
<dd>Specific attribute handle to assign (optional, auto-assigned if omitted)</dd> 
<dt><b>Example Register Generic Access as included service</b></dt> 
<dd> <pre><b>&gt; register-includes 0x1800</b></pre>  </dd> 
<dt><b>Example Register Battery Service as included at handle 21</b></dt> 
<dd> <pre><b>&gt; register-includes 0x180F 0x0015</b></pre>  </dd> 
<dt><b>Example Register custom service as included</b></dt> 
<dd> <pre><b>&gt; register-includes 12345678-1234-5678-9abc-123456789abc</b></pre>  </dd>
</dl><h3>unregister-includes</h3>
<p>Removes an included service relationship, simplifying the service structure.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; unregister-includes &lt;Service-UUID&gt; &lt;Inc-UUID&gt;</b></dd> 
<dt><b>&lt;Service-UUID&gt;</b></dt> 
<dd>Parent service UUID that contains the included service</dd> 
<dt><b>&lt;Inc-UUID&gt;</b></dt> 
<dd>Included service UUID to remove from the parent service</dd> 
<dt><b>Example Unregister Battery Service inclusion from Generic Access</b></dt> 
<dd> <pre><b>&gt; unregister-includes 0x1800 0x180F</b></pre>  </dd> 
<dt><b>Example Unregister Device Info inclusion from custom service</b></dt> 
<dd> <pre><b>&gt; unregister-includes 12345678-1234-5678-9abc-123456789abc 0x180A</b></pre>  </dd>
</dl><h3>register-characteristic</h3>
<p>Introduces a new characteristic under a service, specifying its properties and access permissions with flags.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; register-characteristic &lt;UUID&gt; &lt;Flags=read,write,notify...&gt; [handle]</b></dd> 
<dt><b>&lt;UUID&gt;</b></dt> 
<dd>Characteristic UUID to register (16-bit, 32-bit, or 128-bit format)</dd> 
<dt><b>&lt;Flags=read,write,notify...&gt;</b></dt> 
<dd>Comma-separated list of characteristic properties and permissions</dd> 
<dt><b>[handle]</b></dt> 
<dd>Specific attribute handle to assign (optional, auto-assigned if omitted)</dd> 
<dt><b>Example Register Device Name (read-only)</b></dt> 
<dd> <pre><b>&gt; register-characteristic 0x2A00 read</b></pre>  </dd> 
<dt><b>Example Register Battery Level (read + notifications)</b></dt> 
<dd> <pre><b>&gt; register-characteristic 0x2A19 read,notify</b></pre>  </dd> 
<dt><b>Example Register Heart Rate Measurement (notify-only)</b></dt> 
<dd> <pre><b>&gt; register-characteristic 0x2A37 notify</b></pre>  </dd> 
<dt><b>Example Register Device Name (read + write)</b></dt> 
<dd> <pre><b>&gt; register-characteristic 0x2A00 read,write</b></pre>  </dd> 
<dt><b>Example Register Battery Level (read + write + notify)</b></dt> 
<dd> <pre><b>&gt; register-characteristic 0x2A19 read,write,notify</b></pre>  </dd> 
<dt><b>Example Register Temperature (read + indications)</b></dt> 
<dd> <pre><b>&gt; register-characteristic 0x2A6E read,indicate</b></pre>  </dd> 
<dt><b>Example Register Device Name at handle 3</b></dt> 
<dd> <pre><b>&gt; register-characteristic 0x2A00 read 0x0003</b></pre>  </dd> 
<dt><b>Example Register Battery Level at handle 19</b></dt> 
<dd> <pre><b>&gt; register-characteristic 0x2A19 read,notify 0x0013</b></pre>  </dd> 
<dt><b>Example Register custom characteristic with full capabilities</b></dt> 
<dd> <pre><b>&gt; register-characteristic 12345678-1234-5678-9abc-123456789abc read,write,notify</b></pre>  </dd> 
<dt><b>Example Register custom write-only characteristic</b></dt> 
<dd> <pre><b>&gt; register-characteristic ABCD1234-ABCD-1234-ABCD-123456789ABC write-without-response</b></pre>  </dd> 
<dt><b>Example Register with all flags</b></dt> 
<dd> <pre><b>&gt; register-characteristic 0x2A00 read,write,write-without-response,notify,indicate</b></pre>  </dd>
</dl><h3>unregister-characteristic</h3>
<p>Eliminates a characteristic from a service, removing its functionality.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; unregister-characteristic &lt;UUID/object&gt;</b></dd> 
<dt><b>&lt;UUID/object&gt;</b></dt> 
<dd>Characteristic UUID or object path of the characteristic to unregister</dd> 
<dt><b>Example Unregister Device Name characteristic</b></dt> 
<dd> <pre><b>&gt; unregister-characteristic 0x2A00</b></pre>  </dd> 
<dt><b>Example Unregister Battery Level characteristic</b></dt> 
<dd> <pre><b>&gt; unregister-characteristic 0x2A19</b></pre>  </dd> 
<dt><b>Example Unregister custom characteristic</b></dt> 
<dd> <pre><b>&gt; unregister-characteristic 12345678-1234-5678-9abc-123456789abc</b></pre>  </dd> 
<dt><b>Example Unregister characteristic by object path</b></dt> 
<dd> <pre><b>&gt; unregister-characteristic /org/bluez/example/service0/char0</b></pre>  </dd> 
<dt><b>Example Unregister another characteristic</b></dt> 
<dd> <pre><b>&gt; unregister-characteristic /org/bluez/example/service1/char1</b></pre>  </dd>
</dl><h3>register-descriptor</h3>
<p>Adds a descriptor to a characteristic, further defining its behavior and access controls.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; register-descriptor &lt;UUID&gt; &lt;Flags=read,write...&gt; [handle]</b></dd> 
<dt><b>&lt;UUID&gt;</b></dt> 
<dd>Descriptor UUID to register (16-bit, 32-bit, or 128-bit format)</dd> 
<dt><b>&lt;Flags=read,write...&gt;</b></dt> 
<dd>Comma-separated list of descriptor properties and permissions</dd> 
<dt><b>[handle]</b></dt> 
<dd>Specific attribute handle to assign (optional, auto-assigned if omitted)</dd> 
<dt><b>Example Register Client Characteristic Configuration</b></dt> 
<dd> <pre><b>&gt; register-descriptor 0x2902 read,write</b></pre>  </dd> 
<dt><b>Example Register Characteristic User Description</b></dt> 
<dd> <pre><b>&gt; register-descriptor 0x2901 read</b></pre>  </dd> 
<dt><b>Example Register Characteristic Presentation Format</b></dt> 
<dd> <pre><b>&gt; register-descriptor 0x2904 read</b></pre>  </dd> 
<dt><b>Example Register CCCD at handle 5</b></dt> 
<dd> <pre><b>&gt; register-descriptor 0x2902 read,write 0x0005</b></pre>  </dd> 
<dt><b>Example Register User Description at handle 21</b></dt> 
<dd> <pre><b>&gt; register-descriptor 0x2901 read 0x0015</b></pre>  </dd> 
<dt><b>Example Register custom descriptor</b></dt> 
<dd> <pre><b>&gt; register-descriptor 12345678-1234-5678-9abc-123456789abc read,write</b></pre>  </dd> 
<dt><b>Example Register custom read-only descriptor</b></dt> 
<dd> <pre><b>&gt; register-descriptor ABCD1234-ABCD-1234-ABCD-123456789ABC read</b></pre>  </dd> 
<dt><b>Example Register Valid Range descriptor</b></dt> 
<dd> <pre><b>&gt; register-descriptor 0x2906 read</b></pre>  </dd> 
<dt><b>Example Register External Report Reference</b></dt> 
<dd> <pre><b>&gt; register-descriptor 0x2907 read</b></pre>  </dd> 
<dt><b>Example Register Report Reference</b></dt> 
<dd> <pre><b>&gt; register-descriptor 0x2908 read</b></pre>  </dd>
</dl><h3>unregister-descriptor</h3>
<p>Removes a descriptor from a characteristic, simplifying its behavior.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; unregister-descriptor &lt;UUID/object&gt;</b></dd> 
<dt><b>&lt;UUID/object&gt;</b></dt> 
<dd>Descriptor UUID or object path of the descriptor to unregister</dd> 
<dt><b>Example Unregister Client Characteristic Configuration</b></dt> 
<dd> <pre><b>&gt; unregister-descriptor 0x2902</b></pre>  </dd> 
<dt><b>Example Unregister Characteristic User Description</b></dt> 
<dd> <pre><b>&gt; unregister-descriptor 0x2901</b></pre>  </dd> 
<dt><b>Example Unregister custom descriptor</b></dt> 
<dd> <pre><b>&gt; unregister-descriptor 12345678-1234-5678-9abc-123456789abc</b></pre>  </dd> 
<dt><b>Example Unregister descriptor by object path</b></dt> 
<dd> <pre><b>&gt; unregister-descriptor /org/bluez/example/service0/char0/desc0</b></pre>  </dd> 
<dt><b>Example Unregister another descriptor</b></dt> 
<dd> <pre><b>&gt; unregister-descriptor /org/bluez/example/service1/char1/desc1</b></pre>  </dd>
</dl><h2>RESOURCES</h2>
<p>&lt;http://www.bluez.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;linux-bluetooth@vger.kernel.org&gt;</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>
