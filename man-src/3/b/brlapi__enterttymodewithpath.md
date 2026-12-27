---
title: "brlapi__enterttymodewithpath(3)"
name: "brlapi__enterttymodewithpath"
section: "3"
letter: "b"
url: "/docs/linux/man/3-brlapi__enterttymodewithpath/"
description: "brlapi_tty – Entering & leaving tty mode"
---

<p>brlapi_tty – Entering &amp; leaving tty mode</p>
<p> <br/> - How to take control of ttys for direct braille display / read.</p>
 <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define BRLAPI_TTY_DEFAULT -1</code></pre><h3>Functions</h3><pre><code>int BRLAPI_STDCALL brlapi_enterTtyMode (int tty, const char *driver)
int BRLAPI_STDCALL brlapi__enterTtyMode (brlapi_handle_t *handle, int tty, const char *driver)
int BRLAPI_STDCALL brlapi_enterTtyModeWithPath (const int *ttys, int count, const char *driver)
int BRLAPI_STDCALL brlapi__enterTtyModeWithPath (brlapi_handle_t *handle, const int *ttys, int count, const char *driver)
int BRLAPI_STDCALL brlapi_leaveTtyMode (void)
int BRLAPI_STDCALL brlapi__leaveTtyMode (brlapi_handle_t *handle)
int BRLAPI_STDCALL brlapi_setFocus (int tty)
int BRLAPI_STDCALL brlapi__setFocus (brlapi_handle_t *handle, int tty)</code></pre><h2>Detailed Description</h2>
<p>Before being able to write on the braille display, the application must tell the server which tty it will handle.</p>

<p>The application must also specify how braille keys will be delivered to it. Two ways are possible:</p>

<ul> <li>driver-specific keycodes: applications will get values specific to each braille driver, since the keycode, as defined in the driver will be given for each key event (press or release). Using them leads to building highly driver-dependent applications, which can yet sometimes be useful to mimic existing proprietary applications for instance.</li> <li>commands: applications will get exactly the same values as <i>brltty</i>. This allows driver-independent clients, which will hopefully be nice to use with a lot of different terminals.</li>
</ul>
<p><b>See also</b></p>
<p><b>brlapi_readKey()</b></p> <h2>Macro Definition Documentation</h2> <h3>#define BRLAPI_TTY_DEFAULT -1</h3>
<p>Select the default tty.</p>

<p>The library takes the following steps:</p>
<dl> 
<dt>1.</dt> 
<dd>Try to get the tty number from the WINDOWID environment variable (for the xterm case).</dd> 
<dt>2.</dt> 
<dd>Try to get the tty number from the CONTROLVT environment variable.</dd> 
<dt>3.</dt> 
<dd>Read /proc/self/stat (on Linux).</dd>
</dl>
<p><b>See also</b></p>
<p><b>brlapi_enterTtyMode()</b></p> <h2>Function Documentation</h2> <h3>int <b>BRLAPI_STDCALL</b> brlapi__enterTtyMode (<b>brlapi_handle_t</b> * handle, int tty, const char * driver)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi__enterTtyModeWithPath (<b>brlapi_handle_t</b> * handle, const int * ttys, int count, const char * driver)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi__leaveTtyMode (<b>brlapi_handle_t</b> * handle)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi__setFocus (<b>brlapi_handle_t</b> * handle, int tty)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi_enterTtyMode (int tty, const char * driver)</h3>
<p>Ask for some tty, with some key mechanism</p>

<p><b>Parameters</b></p>
<p><i>tty</i></p><ul> <li>If tty&gt;=0 then take control of the specified tty.</li> <li>If tty==<b>BRLAPI_TTY_DEFAULT</b> then take control of the default tty.</li>
</ul>
<p><i>driver</i> tells how the application wants <b>brlapi_readKey()</b> to return key presses. NULL or &quot;&quot; means BRLTTY commands are required, whereas a driver name means that driver-specific keycodes are expected.</p> <p><b>Returns</b></p>
<p>the used tty number on success, -1 on error</p>
<p>WINDOWPATH and WINDOWID should be propagated when running remote applications via ssh, for instance, along with BRLAPI_HOST and the authorization key (see SendEnv in <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5) and AcceptEnv in <a href="/docs/linux/man/5-sshd_config/">sshd_config</a>(5))</p>

<p>Once <b>brlapi_enterTtyMode()</b> is called, <b>brlapi_leaveTtyMode()</b> has to be called before calling <b>brlapi_enterTtyMode()</b> again.</p>

<p>If the application does not want to take control of a particular tty, but keep control on all ttys, brlapi_enterTtyModeWithPath should be called instead with nttys equal to 0. This is usually what a screen reader wants to use.</p>

<p>TODO: document which functions work in TTY mode only.</p>

<p><b>See also</b></p>
<p><b>brlapi_leaveTtyMode()</b> <b>brlapi_readKey()</b></p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi_enterTtyModeWithPath (const int * ttys, int count, const char * driver)</h3>
<p>Ask for some tty specified by its path in the tty tree, with some key mechanism</p>

<p><b>Parameters</b></p>
<p><i>ttys</i> points on the array of ttys representing the tty path to be got. Can be NULL if nttys is 0.
<br/>
<i>count</i> gives the number of elements in ttys.
<br/>
<i>driver</i> has the same meaning as in <b>brlapi_enterTtyMode()</b></p>
<p>Providing nttys == 0 means to get the root, which is usually what a screen readers wants to use.</p>

<p>The content of WINDOWPATH or XDG_VTNR will always be prepended to the given ttys array, so the application does not need to determine by itself where it is running.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p>
<p><b>See also</b></p>
<p><b>brlapi_enterTtyMode()</b></p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi_leaveTtyMode (void )</h3>
<p>Stop controlling the tty</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p>
<p><b>See also</b></p>
<p><b>brlapi_enterTtyMode()</b></p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi_setFocus (int tty)</h3>
<p>Tell the current tty to brltty</p>

<p>This is intended for focus tellers, such as brltty, xbrlapi, screen, ... <b>brlapi_enterTtyMode()</b> must have been called beforehand to tell where this focus applies in the tty tree.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p>
<p><b>See also</b></p>
<p><b>brlapi_enterTtyMode()</b> <b>brlapi_leaveTtyMode()</b></p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for BrlAPI from the source code.</p>
