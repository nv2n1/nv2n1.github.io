---
title: "Mail::MtPolicyd::Plugin(3)"
name: "mail-mtpolicyd-plugin"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-plugin/"
description: "Mail::MtPolicyd::Plugin – a base class for plugins"
---

<p>Mail::MtPolicyd::Plugin – a base class for plugins</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>ATTRIBUTES</h2> <h3>name</h3>
<p>Contains a string with the name of this plugin as specified in the configuration.</p> <h3>log_level (default: 4)</h3>
<p>The log_level used when the plugin calls $self-&gt;log( $r, $msg ).</p> <h2>METHODS</h2> <h3>run( $r )</h3>
<p>This method has be implemented by the plugin which inherits from this base class.</p> <h3>log( $r, $msg )</h3>
<p>This method could be used by the plugin to log something.</p>
<p>Since this is mostly for debugging the default is to log plugin specific messages with log_level=4. (see log_level attribute)</p> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
