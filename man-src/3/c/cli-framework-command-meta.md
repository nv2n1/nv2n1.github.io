---
title: "CLI::Framework::Command::Meta(3)"
name: "cli-framework-command-meta"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cli-framework-command-meta/"
description: "CLI::Framework::Command::Meta – Represent \"metacommands\" (app-aware commands)"
---

<p>CLI::Framework::Command::Meta – Represent &quot;metacommands&quot; (app-aware commands)</p> <h2>DESCRIPTION</h2>
<p>This class is a subclass of CLI::Framework::Command. It defines &quot;metacommands&quot;, commands that are application-aware (and thus, implicitly aware of all other commands registered within the application). Metacommands have methods that set and retrieve a reference to the application within which they are running.</p>
<p>This class exists as a separate class because, with few exceptions, commands should be independent of the application they are associated with and should not affect that application. Metacommands represent the exception to that rule. In the exceptional cases, your command will inherit from this one instead of &quot;CLI::Framework::Command&quot;.</p> <h2>WHEN TO BUILD METACOMMANDS VS REGULAR COMMANDS</h2>
<p>See tutorial advice on this topic.</p> <h2>METHODS</h2> <h3><b>get_app()</b> / set_app( $app )</h3>
<p>Retrieve or set the application object associated with a metacommand object.</p>

<pre>    $app = $command-&gt;get_app();
    $command-&gt;set_app( $app );
</pre> <h2>SEE ALSO</h2>
<p>CLI::Framework::Command</p>
<p>CLI::Framework::Application</p>
