---
title: "brlapi__getFileDescriptor(3)"
name: "brlapi__getfiledescriptor"
section: "3"
letter: "b"
url: "/docs/linux/man/3-brlapi__getfiledescriptor/"
description: "brlapi_connection – Connecting to BrlAPI"
---

<p>brlapi_connection – Connecting to BrlAPI</p> <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct brlapi_connectionSettings_t Settings structure for BrlAPI connection.</p><h3>Macros</h3><pre><code>#define BRLAPI_SOCKETPORTNUM 4101
#define BRLAPI_SOCKETPORT '4101'
#define BRLAPI_SOCKETPATH '/var/lib/BrlAPI'
#define BRLAPI_ETCDIR '/etc'
#define BRLAPI_AUTHKEYFILE 'brlapi.key'
#define BRLAPI_DEFAUTH_KEYFILE 'keyfile:' BRLAPI_ETCDIR '/' BRLAPI_AUTHKEYFILE
#define BRLAPI_DEFAUTH_POLKIT ''
#define BRLAPI_DEFAUTH BRLAPI_DEFAUTH_KEYFILE BRLAPI_DEFAUTH_POLKIT
#define BRLAPI_INVALID_FILE_DESCRIPTOR -1
#define BRLAPI_SETTINGS_INITIALIZER { NULL, NULL }</code></pre><h3>Typedefs</h3><pre><code>typedef int brlapi_fileDescriptor</code></pre><h3>Functions</h3><pre><code>brlapi_fileDescriptor BRLAPI_STDCALL brlapi_openConnection (const brlapi_connectionSettings_t *desiredSettings, brlapi_connectionSettings_t *actualSettings)
brlapi_fileDescriptor BRLAPI_STDCALL brlapi__openConnection (brlapi_handle_t *handle, const brlapi_connectionSettings_t *desiredSettings, brlapi_connectionSettings_t *actualSettings)
brlapi_fileDescriptor BRLAPI_STDCALL brlapi_getFileDescriptor (void)
brlapi_fileDescriptor BRLAPI_STDCALL brlapi__getFileDescriptor (brlapi_handle_t *handle)
void BRLAPI_STDCALL brlapi_closeConnection (void)
void BRLAPI_STDCALL brlapi__closeConnection (brlapi_handle_t *handle)</code></pre><h2>Detailed Description</h2>
<p>Before calling any other function of the library, calling <b>brlapi_openConnection()</b> is needed to establish a connection to <i>BrlAPI</i> 's server. When the connection is not needed any more, <b>brlapi_closeConnection()</b> must be called to close the connection.</p> <h2>Macro Definition Documentation</h2> <h3>#define BRLAPI_AUTHKEYFILE 'brlapi.key'</h3>
<p>Default name of the file containing <i>BrlAPI</i> 's authorization key</p>

<p>This name is relative to BRLAPI_ETCDIR</p> <h3>#define BRLAPI_DEFAUTH <b>BRLAPI_DEFAUTH_KEYFILE</b> <b>BRLAPI_DEFAUTH_POLKIT</b></h3> <h3>#define BRLAPI_DEFAUTH_KEYFILE 'keyfile:' <b>BRLAPI_ETCDIR</b> '/' <b>BRLAPI_AUTHKEYFILE</b></h3>
<p>Default authorization setting</p> <h3>#define BRLAPI_DEFAUTH_POLKIT ''</h3> <h3>#define BRLAPI_ETCDIR '/etc'</h3>
<p><i>brltty</i> 's settings directory</p>

<p>This is where authorization key and driver-dependent key names are found for instance.</p> <h3>#define BRLAPI_INVALID_FILE_DESCRIPTOR -1</h3>
<p>Invalid value for <b>brlapi_fileDescriptor</b></p>

<p>This is returned by <b>brlapi_getFileDescriptor()</b> when the connection is closed.</p> <h3>#define BRLAPI_SETTINGS_INITIALIZER { NULL, NULL }</h3>
<p>Allows to initialize a structure of type <i></i><b>brlapi_connectionSettings_t</b><i></i><b> * with default values.</b></p> <h3>#define BRLAPI_SOCKETPATH '/var/lib/BrlAPI'</h3>
<p>Default unix path on which connections to <i>BrlAPI</i> can be established</p> <h3>#define BRLAPI_SOCKETPORT '4101'</h3> <h3>#define BRLAPI_SOCKETPORTNUM 4101</h3>
<p>Default port number on which connections to <i>BrlAPI</i> can be established</p> <h2>Typedef Documentation</h2> <h3>typedef int <b>brlapi_fileDescriptor</b></h3>
<p>OS-dependent file descriptor type</p>

<p>This is the type for file descriptors returned by <b>brlapi_openConnection()</b> and <b>brlapi_getFileDescriptor()</b>.</p> <h2>Function Documentation</h2> <h3>void <b>BRLAPI_STDCALL</b> brlapi__closeConnection (<b>brlapi_handle_t</b> * handle)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3><b>brlapi_fileDescriptor</b> <b>BRLAPI_STDCALL</b> brlapi__getFileDescriptor (<b>brlapi_handle_t</b> * handle)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3><b>brlapi_fileDescriptor</b> <b>BRLAPI_STDCALL</b> brlapi__openConnection (<b>brlapi_handle_t</b> * handle, const <b>brlapi_connectionSettings_t</b> * desiredSettings, <b>brlapi_connectionSettings_t</b> * actualSettings)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>void <b>BRLAPI_STDCALL</b> brlapi_closeConnection (void )</h3>
<p>Cleanly close the socket</p>

<p>This function locks until a closing acknowledgement is received from the server. The socket is then freed, so the file descriptor <b>brlapi_openConnection()</b> gave has no meaning any more</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3><b>brlapi_fileDescriptor</b> <b>BRLAPI_STDCALL</b> brlapi_getFileDescriptor (void )</h3>
<p>Return the file descriptor used by the BrlAPI connection</p>

<p>This allows to use it with select(), g_io_add_watch(), XtAppAddInput(), etc.</p>

<p>BRLAPI_INVALID_FILE_DESCRIPTOR is returned when the connection was closed.</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3><b>brlapi_fileDescriptor</b> <b>BRLAPI_STDCALL</b> brlapi_openConnection (const <b>brlapi_connectionSettings_t</b> * desiredSettings, <b>brlapi_connectionSettings_t</b> * actualSettings)</h3>
<p>Open a socket and connect it to <i>BrlAPI</i> 's server</p>

<p>This function first loads an authorization key as specified in settings. It then creates a TCP socket and connects it to the specified machine, on the specified port. It writes the authorization key on the socket and waits for acknowledgement.</p>

<p><b>Returns</b></p>
<p>the file descriptor, or BRLAPI_INVALID_FILE_DESCRIPTOR on error</p>
<p><b>Note</b></p>
<p>The file descriptor is returned in case the client wants to communicate with the server without using <i>libbrlapi</i> functions. If it uses them however, it won't have to pass the file descriptor later, since the library keeps a copy of it. But that also means that <b>brlapi_openConnection()</b> may be called several times, but <i>libbrlapi</i> functions will always work with the last call's descriptor</p>
<p><b>Example:</b></p> 

<pre>if (brlapi_openConnection(&amp;settings,&amp;settings)&lt;0) {
 fprintf(stderr,&quot;couldn't connect to BrlAPI at %s: %s\n&quot;,
  settings.host, brlapi_strerror(&amp;brlapi_error));
 exit(1);
}
</pre> <p><b>Errors:</b></p>
<p><i>BrlAPI</i> might not be on this TCP port, the host name might not be resolvable, the authorization may fail,...</p>
<p><b>Parameters</b></p>
<p><i>desiredSettings</i> this gives the desired connection parameters, as described in <b>brlapi_connectionSettings_t</b>. If NULL, defaults values are used, so that it is generally a good idea to give NULL as default, and only fill a <b>brlapi_connectionSettings_t</b> structure when the user gave parameters to the program for instance;
<br/>
<i>actualSettings</i> if not NULL, parameters which were actually used are stored here, if the application ever needs them. Since they are constant strings, or come from a getenv call, these must not be freed by the application.</p>
<p><b>See also</b></p>
<p><b>brlapi_connectionSettings_t</b> <b>brlapi_writePacket()</b> <b>brlapi_readPacketHeader()</b> <b>brlapi_readPacketContent()</b> <b>brlapi_readPacket()</b></p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for BrlAPI from the source code.</p>
