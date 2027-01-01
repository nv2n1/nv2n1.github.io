---
title: "SoEngineOutput(3)"
name: "soengineoutput"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soengineoutput/"
description: "SoEngineOutput – class for all engine outputs"
---

<p>SoEngineOutput – class for all engine outputs</p> <h2>INHERITS FROM</h2>
<p>SoEngineOutput</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/engines/SoEngine.h&gt;</code></pre><p>Methods from class SoEngineOutput:</p><p>SoType getConnectionType() const int getForwardConnections(SoFieldList &amp;list) const void enable(SbBool flag) SbBool isEnabled() const SoEngine* getContainer() const</p><h2>DESCRIPTION</h2>
<p><b>SoEngineOuput</b> is the class for all engine output fields. There is no public constructor routine for this class. Only the engine classes create instances of <b>SoEngineOutput</b>.</p>
<p>Each engine creates one or more engine outputs. The type of the output is documented in the engine reference pages. There is also an <b>SoEngineOutput</b> method for querying the connection type.</p>
<p>The application can at any time enable or disable the engine outputs. By default the engine outputs are enabled.</p> <h2>METHODS</h2><p><b>SoType	</b><b></b><b>getConnectionType</b><b>() const</b> <br/> <br/> Returns the type of field this output can connect to.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>getForwardConnections</b><b>(SoFieldList &amp;list) const</b> <br/> <br/> Returns the number of fields this output is writing to, and adds pointers to those fields to the given list.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>enable</b><b>(SbBool flag)</b> <br/> <br/> Enables or disables all connections from this ouptut. If the connections are disabled, values will not be output along them. By default, outputs are enabled.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isEnabled</b><b>() const</b> <br/> <br/> Returns TRUE if this output is currently enabled.</p>
<p> <br/> <br/> <b>SoEngine*	</b><b></b><b>getContainer</b><b>() const</b> <br/> <br/> Returns containing engine.</p>
 <h2>SEE ALSO</h2>
<p><b>SoEngine</b></p>
