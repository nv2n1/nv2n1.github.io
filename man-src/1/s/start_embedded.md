---
title: "start_embedded(1)"
name: "start_embedded"
section: "1"
letter: "s"
url: "/docs/linux/man/1-start_embedded/"
description: "start_embedded – OTP start script example for Unix"
---

<p>start_embedded – OTP start script example for Unix</p> <h2>DESCRIPTION</h2>
<p>The <i>start_embedded</i> script is an example script on how to start up the Erlang system in embedded mode on Unix.</p>

<p>For more information about the use, see the Embedded System User's Guide in System Documentation.</p>

<dl> 
 
<dd> <pre>start_embedded [ data_file ]
    </pre>  </dd>
</dl>
<p>Argument:</p>
<p>data_file</p>
<p>Optional. Specifies what <i>start_erl.data</i> file to use.</p> 
<p>Environment variable <i>RELDIR</i> can be set before calling this example, which sets the directory where to find the release files.</p>
 <h3>See Also</h3>
<p><i>run_erl(1)</i>, <i>start_erl(1)</i></p>
