---
title: "rlm_digest(5)"
name: "rlm_digest"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rlm_digest/"
description: "rlm_digest – FreeRADIUS Module"
---

<p>rlm_digest – FreeRADIUS Module</p> <h2>DESCRIPTION</h2>
<p>The <i>rlm_digest</i> module authenticates RADIUS Access-Request packets that contain Cisco SIP digest authentication attributes. The module should be listed in the <i>authorize</i> and <i>authenticate</i> sections of <i>radiusd.conf</i>.</p> <h2>CONFIGURATION</h2>
<p>The digest module requires no additional configuration items. When it is being used to authenticate requests, however, it does require access to the clear-text password for the user. Hashed passwords are not acceptable, and will not work.</p> <h2>EXAMPLES</h2>
<p>Add the following lines to the top of your 'raddb/users' file:</p>
 <pre>#---
test	Auth-Type := Digest, User-Password = &quot;test&quot;
	Reply-Message = &quot;Hello, test with digest&quot;
#---</pre> 
<p>Once the server has been started (debugging mode is recommended), use '<i>radclient</i> to send the following packet to the server:</p>
 <pre>$  radclient -f digest localhost auth testing123</pre> 
<p>Where 'digest' is a file containing:</p>
 <pre>  User-Name = &quot;test&quot;,
  Digest-Response = &quot;631d6d73147add2f9e437f59bbc3aeb7&quot;,
  Digest-Realm = &quot;testrealm&quot;,
  Digest-Nonce = &quot;1234abcd&quot;,
  Digest-Method = &quot;INVITE&quot;,
  Digest-URI = &quot;sip:5555551212@example.com&quot;,
  Digest-Algorithm = &quot;MD5&quot;,
  Digest-User-Name = &quot;test&quot;,
  Message-Authenticator = &quot;&quot;</pre> 
<p>You should see the authentication succeed.</p>
 <h2>SECTIONS</h2>
<p><b>authorize,</b> <b>authenticate</b></p> <h2>FILES</h2>
<p><i>/etc/freeradius/3.0/radiusd.conf,</i> <i>draft-sterman-aaa-sip-00.txt</i></p> <h2>AUTHOR</h2>
<p>Alan DeKok &lt;aland@ox.org&gt;</p>
