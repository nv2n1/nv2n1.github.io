---

title: "usbguard(1)"
name: "usbguard"
section: "1"
letter: "u"
url: "/docs/linux/man/1-usbguard/"
description: "usbguard – USBGuard command-line interface"
---

<p>usbguard – USBGuard command-line interface</p> <h2>SYNOPSIS</h2>
<p>usbguard [OPTIONS] &lt;subcommand&gt; [SUBCOMMAND-OPTIONS] ...</p><p>usbguard get-parameter name</p><p>usbguard set-parameter name value</p><p>usbguard list-devices</p><p>usbguard allow-device id | rule | partial-rule</p><p>usbguard block-device id | rule | partial-rule</p><p>usbguard reject-device id | rule | partial-rule</p><p>usbguard list-rules</p><p>usbguard append-rule rule</p><p>usbguard remove-rule id</p><p>usbguard generate-policy</p><p>usbguard watch</p><p>usbguard read-descriptor file</p><p>usbguard add-user name</p><p>usbguard remove-user name</p><h2>DESCRIPTION</h2>
<p>The usbguard command provides a command-line interface (CLI) to a running <a href="/docs/linux/man/8-usbguard-daemon/">usbguard-daemon</a>(8) instance. It also provides a tool for generating initial USBGuard policies based on USB devices connected to the system.</p> <h2>SUBCOMMANDS</h2> <h3>get-parameter [<i>OPTIONS</i>] <i>name</i></h3>
<p>Get the value of a runtime parameter. Parameter <i>name</i> is one of <i>InsertedDevicePolicy</i> and <i>ImplicitPolicyTarget</i>.</p>
<p>Available options:</p>
<p><b>-h, --help</b></p>
<p>Show help.</p> <h3>set-parameter [<i>OPTIONS</i>] <i>name</i> <i>value</i></h3>
<p>Set the value of a runtime parameter. Parameter <i>name</i> is one of <i>InsertedDevicePolicy</i> and <i>ImplicitPolicyTarget</i>.</p>
<p>Available options:</p>
<p><b>-v, --verbose</b></p>
<p>Print the previous and new attribute value.</p>
<p><b>-h, --help</b></p>
<p>Show help.</p> <h3>list-devices [<i>OPTIONS</i>]</h3>
<p>List all USB devices recognized by the USBGuard daemon.</p>
<p>Available options:</p>
<p><b>-a, --allowed</b></p>
<p>List allowed devices.</p>
<p><b>-b, --blocked</b></p>
<p>List blocked devices.</p>
<p><b>-t, --tree</b></p>
<p>List devices in a tree format.</p>
<p><b>-h, --help</b></p>
<p>Show help.</p> <h3>allow-device [<i>OPTIONS</i>] &lt; <i>id</i> | <i>rule</i> | <i>partial-rule</i> &gt;</h3>
<p>Authorize a device to interact with the system. The device can be identified by either a device <i>id</i>, <i>rule</i> or <i>partial-rule</i> (rule without target). Both <i>rule</i> and <i>partial-rule</i> can be used to allow multiple devices at once. Note that <i>id</i> refers to the internal device-rule ID (the very first number of the list-devices command output) rather than the device’s ID attribute.</p>
<p>Available options:</p>
<p><b>-p, --permanent</b></p>
<p>Make the decision permanent. A device specific allow rule will be appended to the current policy.</p>
<p><b>-h, --help</b></p>
<p>Show help.</p> <h3>block-device [<i>OPTIONS</i>] &lt; <i>id</i> | <i>rule</i> | <i>partial-rule</i> &gt;</h3>
<p>Deauthorize a device. The device can be identified by either a device <i>id</i>, <i>rule</i> or <i>partial-rule</i> (rule without target). Both <i>rule</i> and <i>partial-rule</i> can be used to block multiple devices at once. Note that <i>id</i> refers to the internal device-rule ID (the very first number of the list-devices command output) rather than the device’s ID attribute.</p>
<p>Available options:</p>
<p><b>-p, --permanent</b></p>
<p>Make the decision permanent. A device specific block rule will be appended to the current policy.</p>
<p><b>-h, --help</b></p>
<p>Show help.</p> <h3>reject-device [<i>OPTIONS</i>] &lt; <i>id</i> | <i>rule</i> | <i>partial-rule</i> &gt;</h3>
<p>Deauthorize and remove a device. The device can be identified by either a device <i>id</i>, <i>rule</i> or <i>partial-rule</i> (rule without target). Both <i>rule</i> and <i>partial-rule</i> can be used to reject multiple devices at once. Note that <i>id</i> refers to the internal device-rule ID (the very first number of the list-devices command output) rather than the device’s ID attribute.</p>
<p>Available options:</p>
<p><b>-p, --permanent</b></p>
<p>Make the decision permanent. A device specific reject rule will be appended to the current policy.</p>
<p><b>-h, --help</b></p>
<p>Show help.</p> <h3>list-rules [<i>OPTIONS</i>]</h3>
<p>List the rule set (policy) used by the USBGuard daemon.</p>
<p>Available options:</p>
<p><b>-d, --show-devices</b></p>
<p>Show all devices which are affected by the specific rule.</p>
<p><b>-l, --label</b> <i>label</i></p>
<p>Only show rules having a specific label.</p>
<p><b>-h, --help</b></p>
<p>Show help.</p> <h3>append-rule [<i>OPTIONS</i>] <i>rule</i></h3>
<p>Append the <i>rule</i> to the current rule set.</p>
<p>Available options:</p>
<p><b>-a, --after</b> <i>id</i></p>
<p>Append the new rule after a rule with the specified rule <i>id</i>.</p>
<p><b>-t, --temporary</b></p>
<p>Make the decision temporary. The rule policy file will not be updated.</p>
<p><b>-h, --help</b></p>
<p>Show help.</p> <h3>remove-rule [<i>OPTIONS</i>] <i>id</i></h3>
<p>Remove a rule identified by the rule <i>id</i> from the rule set.</p>
<p>Available options:</p>
<p><b>-h, --help</b></p>
<p>Show help.</p> <h3>generate-policy [<i>OPTIONS</i>]</h3>
<p>Generate a rule set (policy) which authorizes the currently connected USB devices.</p>
<p>Available options:</p>
<p><b>-p, --with-ports</b></p>
<p>Generate port specific rules for all devices. By default, port specific rules are generated only for devices which do not export an iSerial value.</p>
<p><b>-P, --no-ports-sn</b></p>
<p>Don’t generate port specific rules for devices without an iSerial value. Without this option, the tool will add a via-port attribute to any device that doesn’t provide a serial number. This is a security measure to limit devices that cannot be uniquely identified to connect only via a specific port. This makes it harder to bypass the policy since the real device will occupy the allowed USB port most of the time.</p>
<p><b>-d, --devpath</b> <i>devpath</i></p>
<p>Only generate a rule for the device at the specified sub path of /sys.</p>
<p><b>-t, --target</b> <i>target</i></p>
<p>Generate an explicit &quot;catch all&quot; rule with the specified target. The target can be one of the following values: <b>allow</b>, <b>block</b>, <b>reject</b></p>
<p><b>-X, --no-hashes</b></p>
<p>Don’t generate a hash attribute for each device.</p>
<p><b>-H, --hash-only</b></p>
<p>Generate a hash-only policy.</p>
<p><b>-L, --ldif</b></p>
<p>Generate a ldif policy for LDAP.</p>
<p><b>-b, --usbguardbase</b> <i>base</i></p>
<p>Generate a ldif policy for LDAP with this base. This option is required when --ldif was specified.</p>
<p><b>-o, --objectclass</b> <i>objectclass</i></p>
<p>Generate a ldif policy for LDAP with this objectClass.</p>
<p><b>-n, --name-prefix</b> <i>prefix</i></p>
<p>Generate a ldif policy for LDAP with this name prefix.</p>
<p><b>-h, --help</b></p>
<p>Show help.</p> <h3>watch [<i>OPTIONS</i>]</h3>
<p>Watch the IPC interface events and print them to stdout.</p>
<p>Available options:</p>
<p><b>-w, --wait</b></p>
<p>Wait for IPC connection to become available.</p>
<p><b>-o, --once</b></p>
<p>Wait only when starting, if needed. Exit when the connection is lost.</p>
<p><b>-e, --exec</b> <i>path</i></p>
<p>Run an executable file located at <i>path</i> for every event. Pass event data to the process via environment variables.</p>
<p><b>-h, --help</b></p>
<p>Show help.</p> <h3>read-descriptor [<i>OPTIONS</i>] <i>file</i></h3>
<p>Read a USB descriptor from a file and print it in human-readable form.</p>
<p>Available options:</p>
<p><b>-h, --help</b></p>
<p>Show help.</p> <h3>add-user <i>name</i> [<i>OPTIONS</i>]</h3>
<p>Create an IPC access control file allowing the user/group identified by <i>name</i> to use the USBGuard IPC bus. The change takes effect only after restarting the <a href="/docs/linux/man/8-usbguard-daemon/">usbguard-daemon</a>(8) instance.</p>
<p>Available options:</p>
<p><b>-u, --user</b></p>
<p>The specified <i>name</i> represents a username or UID (default).</p>
<p><b>-g, --group</b></p>
<p>The specified <i>name</i> represents a groupname or GID.</p>
<p><b>-p, --policy</b> <i>privileges</i></p>
<p>Policy related privileges.</p>
<p><b>-d, --devices</b> <i>privileges</i></p>
<p>Device related privileges.</p>
<p><b>-e, --exceptions</b> <i>privileges</i></p>
<p>Exceptions related privileges.</p>
<p><b>-P, --parameters</b> <i>privileges</i></p>
<p>Run-time parameter related privileges.</p>
<p><b>-h, --help</b></p>
<p>Show help.</p>
<p>Privileges:</p>
<p>The <i>privileges</i> are expected to be in the form of a list separated by a colon:</p>
 <pre>    $ sudo usbguard add-user joe --devices=listen,modify</pre> <p>Consult the <a href="/docs/linux/man/5-usbguard-daemon-conf/">usbguard-daemon.conf</a>(5) man-page for a detailed list of available privileges in each section. You can also use <i>ALL</i> instead of <i>privileges</i> to automatically assign all relevant privileges to a given section.</p> <h3>remove-user <i>name</i> [<i>OPTIONS</i>]</h3>
<p>Remove an IPC access control file associated with the user/group identified by <i>name</i>. The change takes effect only after restarting the <a href="/docs/linux/man/8-usbguard-daemon/">usbguard-daemon</a>(8) instance.</p>
<p>Available options:</p>
<p><b>-u, --user</b></p>
<p>The specified <i>name</i> represents a username or UID (default).</p>
<p><b>-g, --group</b></p>
<p>The specified <i>name</i> represents a groupname or GID.</p>
<p><b>-h, --help</b></p>
<p>Show help.</p> <h2>EXAMPLES</h2>
<p>Generating an initial policy:</p>
 <pre>    $ sudo usbguard generate-policy &gt; rules.conf
    $ vi rules.conf
    (review/modify the rule set)
    $ sudo install -m 0600 -o root -g root rules.conf /etc/usbguard/rules.conf
    $ sudo systemctl restart usbguard</pre> <p>Allow device(s):</p>
 <pre>    # Allow a device by ID(it is the very first number from the list-devices command output)
    $ sudo usbguard allow-device 10
    # Allow all devices named &quot;Dell Wired Multimedia Keyboard&quot;
    $ sudo usbguard allow-device name \&quot;Dell Wired Multimedia Keyboard\&quot;</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-usbguard-daemon/">usbguard-daemon</a>(8), <a href="/docs/linux/man/5-usbguard-daemon-conf/">usbguard-daemon.conf</a>(5), <a href="/docs/linux/man/5-usbguard-rules-conf/">usbguard-rules.conf</a>(5)</p> <h2>BUGS</h2>
<p>If you find a bug in this software or if you’d like to request a feature to be implemented, please file a ticket at https://github.com/USBGuard/usbguard/issues/new.</p> <h2>AUTHOR</h2>
<p>USBGuard was originally written by Daniel Kopeček. Many people have contributed to it.</p> <h2>RESOURCES</h2>
<p>Main web site: https://usbguard.github.io/</p> <h2>COPYING</h2>
<p>License GPLv2+: GNU GPL version 2 or later http://gnu.org/licenses/gpl.html. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
