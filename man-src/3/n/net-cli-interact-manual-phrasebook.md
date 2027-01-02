---
title: "Net::CLI::Interact::Manual::Phrasebook(3)"
name: "net-cli-interact-manual-phrasebook"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-cli-interact-manual-phrasebook/"
description: "Net::CLI::Interact::Manual::Phrasebook – List of Supported CLIs"
---

<p>Net::CLI::Interact::Manual::Phrasebook – List of Supported CLIs</p> <h2>INTRODUCTION</h2>
<p>The bundled phrasebook includes support for a variety of network device CLIs. Many were contributed by users of the module. If you set up a new CLI dictionary, please consider contributing it back! The phrasebook specification is given in Net::CLI::Interact::Phrasebook.</p>
<p>For each supported CLI, there is a name which must be passed in the &quot;personality&quot; option to Net::CLI::Interact's &quot;new()&quot; method; this is the same as the directory containing the phrasebook file.</p>
<p>After that, you can call the included Macros, and the module will use the included Prompt to match the current state of the CLI. More information is available in the Tutorial and Cookbook.</p> <h2>PERSONALITIES</h2>
<p>See the files themselves at the following link for full details: &lt;https://github.com/ollyg/Net-CLI-Interact/tree/master/share/phrasebook&gt;.</p>
<ul> <li>ASA</li> <li>Avaya</li> <li>Bash</li> <li>CatOS</li> <li>Cisco (generic)</li> <li>Csh</li> <li>ExtremeOS</li> <li>F5</li> <li>Fortinet</li> <li>Foundry / Brocade <p>Before connecting to the device you probably want to set the output separator to be:</p>  <pre> $nci-&gt;transport-&gt;ors(&quot;\r\n&quot;);
    </pre> <p>For users of Net::Appliance::Session this should be:</p>  <pre> $session_obj-&gt;nci-&gt;transport-&gt;ors(&quot;\r\n&quot;);
    </pre> </li> <li>FWSM</li> <li>FWSM 3</li> <li>HP</li> <li>IOS</li> <li>JunOS</li> <li>Mikrotik</li> <li>Nortel</li> <li>OVMCLI</li> <li>PIXOS</li> <li>PIXOS 7</li> <li>Qnap</li> <li>RedBack</li> <li>ScreenOS</li> <li>WLC</li> <li>Zyxel</li>
</ul> <h2>SUPPORTING A NEW DEVICE</h2>
<p>In order to support a new device, particularly for the Net::Appliance::Session module, there is a basic set of prompts and macros you must create.</p> <h3>Required Prompts</h3>
<p>With SSH, no &quot;user&quot; prompt is required, but for other transports you should include a prompt named &quot;user&quot; which matches the &quot;&quot;Username:&quot;&quot; prompt presented by the device.</p>

<pre> # example only!
 prompt user
     match /[Uu]sername/
</pre>
<p>With all transports you must provide a &quot;pass&quot; prompt which matches the &quot;&quot;password:&quot;&quot; prompt presented by the device.</p>

<pre> # example only!
 prompt pass
     match /[Pp]assword: ?$/
</pre>
<p>The last essential prompt is of course a simple command line prompt match, and this should be named &quot;generic&quot;.</p>

<pre> # example only!
 prompt generic
     match /&gt; ?$/
</pre> <h3>Desirable Prompt and Macros</h3>
<p>To cleanly disconnect from your device session, you might want to include a macro named &quot;disconnect&quot; with the relevant command. Note there is no need for a &quot;match&quot; statement in this macro, as the device should have detached!</p>

<pre> # example only!
 macro disconnect
     send exit
</pre>
<p>For paging support, include either only a &quot;prompt&quot; macro, or two macros named &quot;enable_paging&quot; and &quot;disable_paging&quot;, depending on what the device requires. In all cases, there must be one substitution (&quot;%s&quot;) which is where the number of page lines will be inserted into the command.</p>

<pre> # example only!
 macro paging
     send terminal length %s
</pre>
<p>For privileged mode (super-user) support, include a prompt named &quot;privileged&quot; first, and then include macros named &quot;begin_privileged&quot; and &quot;end_privileged&quot; to enter and leave the mode, respectively. Note that both macros will require explicit match statements, because the prompt encountered <i>after</i> issuing the command will be different to that encountered before.</p>

<pre> # example only!
 prompt privileged
     match /# ?$/
 
 macro begin_privileged
     send enable
     match user or pass or privileged
 
 macro end_privileged
     send disable
     match generic
</pre>
<p>Similarly for configure mode, include a prompt named &quot;configure&quot; first, and then include macros named &quot;begin_configure&quot; and &quot;end_configure&quot; to enter and leave the mode, respectively. Note that both macros will require explicit match statements, because the prompt encountered <i>after</i> issuing the command will be different to that encountered before.</p>

<pre> # example only!
 prompt configure
     match /\(config[^)]*\)# ?$/
 
 macro begin_configure
     send configure terminal
     match configure
 
 macro end_configure
     send exit
     match privileged
</pre>
