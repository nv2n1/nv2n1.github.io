---
title: "zwrite(1)"
name: "zwrite"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zwrite/"
description: "zwrite – write to another user via Zephyr"
---

<p>zwrite – write to another user via Zephyr</p> <h2>SYNOPSIS</h2>
<pre><code>zwrite [ -a ] [ -d ] [ -v ] [ -q ] [ -t ] [ -u ] [ -o ] [ -n ] [ -l ] [ -C ] [ -U ] [ -O opcode ] [ -s signature ] [ -c class ] [ -i instance ] [ -r realm ] [ -f arg ] [ -S sender ] [ user ... ] [ -m message ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Zwrite</i> sends a message from you to another user through the <i>zephyr(1)</i> notification service. The user must have subscribed to messages of the appropriate class and instance using the <i>zctl(1)</i> program.</p>
<p><i>Zwrite</i> understands the following options.</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>Causes <i>zwrite</i> to send the message authenticated, using <i>Kerberos</i> to perform the authentication. This is the default.</dd> 
<dt><b>-d</b></dt> 
<dd>Causes <i>zwrite</i> to send the message unauthenticated.</dd> 
<dt><b>-v</b></dt> 
<dd>Causes <i>zwrite</i> to print what type of message it is sending, and whether or not it was successful.</dd> 
<dt><b>-q</b></dt> 
<dd>Forces <i>zwrite</i> to suppress information about whether or not the message was sent.</dd> 
<dt><b>-t</b></dt> 
<dd>Prevents <i>zwrite</i> from expanding tabs in the message into appropriate spaces. Normally <i>zwrite</i> will expand any tabs it finds into the appropriate number of spaces to maintain separation based on 8-character tab stops.</dd> 
<dt><b>-l</b></dt> 
<dd>Causes <i>zwrite</i> to ignore `.' on a line by itself in the input and only end a typed message when the user types the end-of-file character (usually control-D). When the input is not a terminal, this is the default action.</dd> 
<dt><b>-u</b></dt> 
<dd>Sends an urgent message. This changes the <i>zephyr</i> instance of the message to ``URGENT''.</dd> 
<dt><b>-o</b></dt> 
<dd>Causes <i>zwrite</i> to ignore the Zephyr variables <i>zwrite-class</i>, <i>zwrite-inst</i>, and <i>zwrite-opcode</i> when picking a default class, instance, and opcode.</dd> 
<dt><b>-n</b></dt> 
<dd>prevents <i>zwrite</i> from sending a PING message to verify the recipient is subscribing to messages. By default, <i>zwrite</i> will send a notice to the destination class, instance, and recipient, with opcode ``PING'' before sending the message. If the PING is sent, and the server response indicates there are no recipients subscribed to your message, <i>zwrite</i> exits without sending a message. When the <b>-n</b> option is used, no PING is sent.</dd> 
<dt><b>-C</b></dt> 
<dd>prepends a &quot;CC:&quot; line to the body of the message indicating the recipients of the message. This is strictly a convenience: the presence of a &quot;CC:&quot; line at the top of a zephyr body does not necessarily indicate that this option was used, or that the message really was sent to the listed users, and its lack doesn't indicate that the message was not sent to multiple users.</dd> 
<dt><b>-U</b></dt> 
<dd>Send an unacked message. <i>zwrite</i> will not wait for acknowledgement that the message was sent, nor will it issue a PING before sending.</dd> 
<dt><b>-s <i>signature</i></b></dt> 
<dd>sets the signature to be included in the message. This overrides both the user's name (as found in the password file) and any setting of the Zephyr variable <i>zwrite-signature</i>. <i>signature</i> must be a single argument, hence when using a shell it should be quoted with double quotes. A <i>signature</i> argument of &quot;&quot; leaves the signature in the message empty.</dd> 
<dt><b>-c <i>class</i></b></dt> 
<dd>Allows a user to specify a different class for the message. This allows a message to be sent to a large group of people with some degree of security. See <i>zephyr(1)</i> and <i>zephyrd(8)</i> for a description of how to restrict access to classes. When this option is specified, the message is sent to recipient &quot;*&quot; unless an additional list of recipients is specified. <br/> This argument may not be used in conjunction with the -f option.</dd> 
<dt><b>-i <i>instance</i></b></dt> 
<dd>Allows a user to specify a different instance than the default. When this option is used, the message is sent to recipient &quot;*&quot; unless an additional list of recipients is specified. This allows a message to be sent to a large group of people (e.g. a development group) just by having the members subscribe to messages of class &quot;MESSAGE&quot;, the specified instance, and recipient &quot;*&quot;. <br/> This argument may not be used in conjunction with the -f option.</dd> 
<dt><b>-r <i>realm</i></b></dt> 
<dd>Allows a user to specify a different realm for the message, if the server supports interrealm Zephyr.</dd> 
<dt><b>-S <i>sender</i></b></dt> 
<dd>Specify a sender. The message will be sent unauthenticated.</dd> 
<dt><b>-F <i>format</i></b></dt> 
<dd>Allows a user to specify a different default format for the message.</dd> 
<dt><b>-O <i>opcode</i></b></dt> 
<dd>Allows a user to specify a different opcode for the message. Some Zephyr notice display programs may use the opcode to decide how to display a notice.</dd> 
<dt><b>-f <i>arg</i></b></dt> 
<dd>Allows a user to specify an argument to be interpreted as a filesystem specification. The class is set to <b>FILSRV</b>. he instance is set to <i>arg</i> as modified: If <i>arg</i> contains no colons (`:'), it is assumed to be a host name, and it is converted into an official host name via <i><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a>(3).</i> If <i>arg</i> contains a colon, the portion preceding the colon is treated as a host name, and the colon and any trailing characters are appended to the offical host name returned by <i>gethostbyname.</i> If the name fails to resolve into an official host name, the instance is set to <i>arg</i> unmodified. <br/> This option may not be used in conjunction with the -c or -i option.</dd> 
<dt><b>-m</b></dt> 
<dd><i>Zwrite</i> sends the remaining arguments on the command line as the message.</dd>
</dl>
<p>If the <i>-m</i> option is not specified, the user is prompted for the message to be sent. The message may be terminated by typing ^D or ``.'' on a line by itself.</p>
<p>The default class for messages is ``MESSAGE'', the default instance is ``PERSONAL'', andthe default opcode is ``'' (an empty string). These defaults can be overridden by setting the Zephyr variables <i>zwrite-class</i>, <i>zwrite-inst</i>, and <i>zwrite-opcode</i>, respectively. Command-line options can override the defaults.</p>
<p>If the class is ``MESSAGE'' and the instance is either ``PERSONAL'' or ``URGENT'', a recipient must be specified. These comparisons are case-sensitive.</p>
<p>Unless the <b>-s</b> option is used, the contents of the Zephyr variable <i>zwrite-signature</i> are used to augment the user's username in the message. If <i>zwrite-signature</i> is not set and the <b>-s</b> option is not specified, the user's full name (as specified in the password file) is used instead.</p> <h2>BUGS</h2>
<p>Tab expansion should really be done by the receiver of the message. <br/> The -u option is provided for compatibility with old versions of <i>zwrite</i> and is not necessarily useful for sending messages to users who do not have old subscription files.</p> <h2>SEE ALSO</h2>
<p>kerberosintro(1), zctl(1), zephyr(1), zwgc(1), zhm(8), zephyrd(8), <a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a>(3) <br/> Project Athena Technical Plan Section E.4.1, `Zephyr Notification Service'</p> <h2>FILES</h2>
<p>/etc/passwd <br/> $ZEPHYR_VARS or $HOME/.zephyr.vars</p> <h2>AUTHOR</h2>
<p>Robert S. French (MIT-Project Athena)</p> <h2>RESTRICTIONS</h2>
<p>Copyright (c) 1987,1988 by the Massachusetts Institute of Technology. All Rights Reserved. <br/> <i>zephyr(1)</i> specifies the terms and conditions for redistribution.</p>
