---

title: "bt-agent(1)"
name: "bt-agent"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bt-agent/"
description: "bt-adapter – a bluetooth agent"
---

<p>bt-adapter – a bluetooth agent</p> <h2>SYNOPSIS</h2>
<p>bt-agent [OPTION...]</p><p>Help Options: -h, --help</p><p>Application Options: -c, --capability=&lt;capability&gt; -p, --pin -d, --daemon</p><h2>DESCRIPTION</h2>
<p>This interactive utility is used to manage incoming Bluetooth requests (eg. request of pincode, request of authorize a connection/service request, etc).</p> <h2>OPTIONS</h2>
<p><b>-h, --help</b> <br/> Show help</p>
<p><b>-c, --capability &lt;capability&gt;</b> <br/> Specify the input and output capabilities of the agent. <br/> `capability` can be one of: <br/> DisplayOnly <br/> DisplayYesNo (default) <br/> KeyboardOnly <br/> NoInputNoOutput <br/> (if this option does not defined - `DisplayYesNo' will be used)</p>
<p><b>-p, --pin &lt;file path&lt;gt</b>&gt; <br/> Use a file that holds a list of authorization codes for each device by name or mac address. <br/> The contents of the file should be in this format: <br/> AA:BB:CC:DD:EE:FF 123456 <br/> RemoteDeviceName * (accept any pin code) <br/> If a pin file is included, it will check the passkey of the pairing device against the key included in the file. It will automatically authorize the device if the key matches, otherwise it will request the user for manual authorization.</p>
<p><b>-d, --daemon</b> <br/> Run the agent as a background process (as a daemon). <br/> The agent will rely on a pin file and request no manual user authorization. Any devices that attempt to pair without a valid passkey defined in the pin file will be automatically rejected.</p> <h2>AUTHOR</h2>
<p>Alexander Orlenko &lt;zxteam@gmail.com&gt;.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-bt-adapter/">bt-adapter</a></i>(1) <i><a href="/docs/linux/man/1-bt-device/">bt-device</a></i>(1) <i><a href="/docs/linux/man/1-bt-network/">bt-network</a></i>(1)</p>
