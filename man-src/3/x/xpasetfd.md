---
title: "xpasetfd(3)"
name: "xpasetfd"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xpasetfd/"
description: "XPASetFd – send data from stdin to one or more XPA servers"
---

<p><b>XPASetFd - send data from stdin to one or more XPA servers</b></p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;xpa.h&gt;
  int XPASetFd(XPA xpa,
               char *template, char *paramlist, char *mode,
               int fd, char **names, char **messages, int n)</code></pre><h2>DESCRIPTION</h2>
<p>Read data from a standard I/O fd and send it to one or more XPA servers whose class:name identifier matches the specified template.</p>
<p>A template of the form &quot;class1:name1&quot; is sent to the XPA name server, which returns a list of at most n matching XPA servers. A connection is established with each of these servers and the paramlist string is passed to the server as the data transfer request is initiated. If an XPA struct is passed to the call, then the persistent connections are updated as described above. Otherwise, temporary connections are made to the servers (which will be closed when the call completes).</p>
<p>The <i>XPASetFd()</i> routine then reads bytes from the specified fd until EOF and sends these bytes to the XPA servers. The final parameter n specifies the maximum number of servers to contact. A string containing the class:name and ip:port of each server is returned in the name array. If a given server returned an error, then the error message will be stored in the associated element of the messages array. NB: if specified, the name and messages arrays must be of size n or greater.</p>
<p>The return value will contain the actual number of servers that were processed. This value thus will hold the number of valid entries in the names and messages arrays, and can be used to loop through these arrays. In names and/or messages is NULL, no information is passed back in that array.</p>
<p>The mode string is of the form: &quot;key1=value1,key2=value2,...&quot; The following keywords are recognized:</p>

<pre>  key           value           default         explanation
  ------        --------        --------        -----------
  ack           true/false      true            if false, don't wait for ack from server (after callback completes)
  verify        true/false      false           send buf from XPASet[Fd] to stdout
</pre>
<p>The ack keyword is useful in cases where one does not want to wait for the server to complete, e.g. is a lot of processing needs to be done on the passed data or when the success of the server operation is not relevant to the client.</p>
<p><b>Example:</b></p>

<pre>  #include &lt;xpa.h&gt;
  #define NXPA 10
  int  i, got;
  int fd;
  char *names[NXPA];
  char *messages[NXPA];
  fd = open(...);
  got = XPASetFd(NULL, &quot;ds9&quot;, &quot;fits&quot;, NULL, fd, names, messages, NXPA);
  for(i=0; i&lt;got; i++){
    if( messages[i] != NULL ){
      /* error processing */
      fprintf(stderr, &quot;ERROR: %s (%s)\n&quot;, messages[i], names[i]);
    }
    if( names[i] )
      free(names[i]);
    if( messages[i] )
      free(messages[i]);
  }
</pre> <h2>SEE ALSO</h2>
<p>See xpa(n) for a list of XPA help pages</p>
