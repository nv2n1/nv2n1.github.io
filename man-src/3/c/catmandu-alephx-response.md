---
title: "Catmandu::AlephX::Response(3)"
name: "catmandu-alephx-response"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-alephx-response/"
description: "Catmandu::AlephX::Response"
---

<pre>  Catmandu::AlephX::Response - base class for xml-responses from the AlephX-server
</pre> <h2>SYNOPSIS</h2>
<pre><code>  All responses from the AlephX-server share the same functionality and keys:
    - expressed in XML
    - name of the parent element is equal to the parameter 'op', except when
      the value in 'op' is not recognized. Then it is set to 'login'.
    - when an internal error occurred, the error is reported in the key 'error'
    - session-id is reported in the key 'session-id'
    - al the other subkeys are be treated as 'data'
  All public methods from Catmandu::AlephX return an object of a subclass of Catmandu::AlepX::Response.
  In case of connection errors, or xml parsing problems, exceptions are thrown.</code></pre><h2>methods</h2> <h3>op</h3>
<pre>  type of 'op'.
</pre> <h3>error</h3>
<pre>  internal error that was reported in the xml response.
  These errors only apply to values in your parameters.
  Other errors, like connection errors or problems while parsing the xml response are thrown as exceptions.
</pre> <h3>session_id</h3>
<pre>  session-id of the current request
</pre> <h3>is_success</h3>
<pre>  This method only checks if there was an internal error in the AlephX-response.
  So it simply tests if the key 'error' was undefined.
  As said before, other errors are thrown as exceptions
</pre>
