---
title: "greetd-ipc(7)"
name: "greetd-ipc"
section: "7"
letter: "g"
url: "/docs/linux/man/7-greetd-ipc/"
description: "greetd-ipc – IPC protocol for greetd"
---

<p>greetd-ipc – IPC protocol for greetd</p> <h2>DESCRIPTION</h2>
<p>This details the interprocess communication (IPC) protocol for <b>greetd</b>(1). This IPC protocol can be used to create and manage sessions under greetd.</p>
<p>The IPC protocol uses a UNIX socket as a method of communication. The path to the socket is stored in the environment variable <i>GREETD_SOCK</i>.</p> <h2>MESSAGE AND REPLY FORMAT</h2>
<p>The format for messages and replies is:</p> <pre>&lt;payload-length&gt; &lt;payload&gt;</pre><p>Where</p><pre>&lt;payload-length&gt; is a 32-bit integer in native byte order
&lt;payload&gt; is a UTF-8-encoded JSON string.</pre> <p>For example, sending the &quot;create_session&quot; command would look like the following hexdump:</p> <pre>00000000  2c 00 00 00 7b 22 74 79  70 65 22 3a 20 22 63 72  |,...{&quot;type&quot;: &quot;cr|
00000010  65 61 74 65 5f 73 65 73  73 69 6f 6e 22 2c 20 22  |eate_session&quot;, &quot;|
00000020  75 73 65 72 6e 61 6d 65  22 3a 20 22 6d 65 22 7d  |username&quot;: &quot;me&quot;}|</pre> <h2>MESSAGES</h2> <h3>Requests</h3>
<table border="1" style="border-style: solid;"> <tr> <td><b>MESSAGE TYPE</b></td> <td><b>FIELDS</b></td> <td><b>PURPOSE</b></td> </tr> <tr> <td>create_session</td> <td>username (string)</td> <td>Creates a session and initiates a login attempted for the given user. The session is ready to be started if a success is returned.</td> </tr> <tr> <td>post_auth_message_response</td> <td>response (string, optional)</td> <td>Answers an authentication message. If the message was informative (info, error), then a response does not need to be set in this message. The session is ready to be started if a success is returned.</td> </tr> <tr> <td>start_session</td> <td>cmd (array of strings), env (array of strings)</td> <td>Requests for the session to be started using the provided command line, adding the supplied environment to that created by PAM. The session will start after the greeter process terminates.</td> </tr> <tr> <td>cancel_session</td> <td></td> <td>Cancels the session that is currently under configuration.</td> </tr>
</table>
 <h3>Responses</h3>
<table border="1" style="border-style: solid;"> <tr> <td><b>MESSAGE TYPE</b></td> <td><b>FIELDS</b></td> <td><b>PURPOSE</b></td> </tr> <tr> <td>success</td> <td></td> <td>Indicates that the request succeeded.</td> </tr> <tr> <td>error</td> <td>error_type (enum as string), description (string)</td> <td>Indicates that the request failed.</td> </tr> <tr> <td>auth_message</td> <td>auth_message_type (enum as string), auth_message (string)</td> <td>Indicates that an authentication message needs to be answered to continue through the authentication flow. There are no limits on the number and type of messages that may be required for authentication to succeed, and a greeter should not make any assumptions about the messages. Must be answered with either post_auth_message_response or cancel_session.</td> </tr>
</table>
 <h3>Authentication message type enums</h3>
<table border="1" style="border-style: solid;"> <tr> <td><b>AUTH MESSAGE TYPE</b></td> <td><b>PURPOSE</b></td> </tr> <tr> <td>visible</td> <td>Indicates that input from the user should be visible when they answer this question.</td> </tr> <tr> <td>secret</td> <td>Indicates that input from the user should be considered secret when they answer this question.</td> </tr> <tr> <td>info</td> <td>Indicates that this message is informative, not a question.</td> </tr> <tr> <td>error</td> <td>Indicates that this message is an error, not a question.</td> </tr>
</table>
 <h3>Error enums</h3>
<table border="1" style="border-style: solid;"> <tr> <td><b>ERROR TYPE</b></td> <td><b>PURPOSE</b></td> </tr> <tr> <td>auth_error</td> <td>Indicates that authentication failed. This is not a fatal error, and is likely caused by incorrect credentials. Handle as appropriate.</td> </tr> <tr> <td>error</td> <td>A general error. See the error description for more information.</td> </tr>
</table>
 <h2>AUTHORS</h2>
<p>Maintained by Kenny Levinsen &lt;contact@kl.wtf&gt;. For more information about greetd development, see https://git.sr.ht/~kennylevinsen/greetd.</p> <h2>SEE ALSO</h2>
<p><b>greetd</b>(1)</p>
