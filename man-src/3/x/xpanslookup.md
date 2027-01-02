---
title: "xpanslookup(3)"
name: "xpanslookup"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xpanslookup/"
description: "XPANSLookup – lookup registered XPA access points"
---

<p><b>XPANSLookup - lookup registered XPA access points</b></p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;xpa.h&gt;
  int XPANSLookup(XPA xpa,
                  char *template, char type,
                  char ***classes, char ***names,
                  char ***methods, char ***infos)</code></pre><h2>DESCRIPTION</h2>
<p>XPA routines act on a class:name identifier in such a way that all access points that match the identifier are processed. It is sometimes desirable to choose specific access points from the candidates that match the template. In order to do this, the XPANSLookup routine can be called to return a list of matches, so that specific class:name instances can then be fed to <i>XPAGet()</i>, <i>XPASet()</i>, etc.</p>

<pre> The first argument is an optional XPA struct. If non-NULL, the
existing name server connection associated with the specified xpa is
used to query the xpans name server for matching templates. Otherwise,
a new (temporary) connection is established with the name server.
</pre>
<p>The second argument to XPANSLookup is the class:name template to match.</p>
<p>The third argument for <i>XPANSLookup()</i> is the type of access and can be any combination of:</p>

<pre>  type          explanation
  ------        -----------
  g             xpaget calls can be made on this access point
  s             xpaset calls can be made on this access point
  i             xpainfo calls can be made on this access point
</pre>
<p>The call typically specifies only one of these at a time.</p>
<p>The final arguments are pointers to arrays that will be filled in and returned by the name server. The name server will allocate and return arrays filled with the classes, names, and methods of all XPA access points that match the template and have the specified type. Also returned are info strings, which generally are used internally by the client routines. These can be ignored (but the strings must be freed). The function returns the number of matches. The returned value can be used to loop through the matches:</p>
<p><b>Example:</b></p>

<pre>  #include &lt;xpa.h&gt;
  char **classes;
  char **names;
  char **methods;
  char **infos;
  int i, n;
  n = XPANSLookup(NULL, &quot;foo*&quot;, &quot;g&quot;, &amp;classes, &amp;names, &amp;methods, &amp;infos);
  for(i=0; i&lt;n; i++){
    [more specific checks on possibilities ...]
    [perhaps a call to XPAGet for those that pass, etc. ...]
    /* don't forget to free alloc'ed strings when done */
    free(classes[i]);
    free(names[i]);
    free(methods[i]);
    free(infos[i]);
  }
  /* free up arrays alloc'ed by names server */
  if( n &gt; 0 ){
    free(classes);
    free(names);
    free(methods);
    free(infos);
  }
</pre>
<p>The specified template also can be a host:port specification, for example:</p>

<pre>  myhost:12345
</pre>
<p>In this case, no connection is made to the name server. Instead, the call will return one entry such that the ip array contains the ip for the specified host and the port array contains the port. The class and name entries are set to the character &quot;?&quot;, since the class and name of the access point are not known.</p> <h2>SEE ALSO</h2>
<p>See xpa(n) for a list of XPA help pages</p>
