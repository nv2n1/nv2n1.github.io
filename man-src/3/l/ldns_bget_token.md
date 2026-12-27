---

title: "ldns_bget_token(3)"
name: "ldns_bget_token"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_bget_token/"
description: "ldns_bget_token, ldns_bgetc, ldns_bskipcs – get tokens from buffers"
---

<p>ldns_bget_token, ldns_bgetc, ldns_bskipcs – get tokens from buffers</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ssize_t ldns_bget_token(ldns_buffer *b, char *token, const char *delim, size_t limit);
int ldns_bgetc(ldns_buffer *buffer);
void ldns_bskipcs(ldns_buffer *buffer, const char *s);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_bget_token</i>() returns a token/char from the buffer b. This function deals with ( and ) in the buffer, and ignores when it finds them. <br/> <b>*b</b>: the buffer to read from <br/> <b>*token</b>: the token is put here <br/> <b>*delim</b>: chars at which the parsing should stop <br/> <b>*limit</b>: how much to read. If 0 the builtin maximum is used <br/> Returns s 0 on error of EOF of b. Otherwise return the length of what is read</p>
<p><i>ldns_bgetc</i>() returns the next character from a buffer. Advances the position pointer with 1. When end of buffer is reached returns EOF. This is the buffer's equivalent for getc(). <br/> <b>*buffer</b>: buffer to read from <br/> Returns EOF on failure otherwise return the character</p>
<p><i>ldns_bskipcs</i>() skips all of the characters in the given string in the buffer, moving the position to the first character that is not in *s. <br/> <b>*buffer</b>: buffer to use <br/> <b>*s</b>: characters to skip <br/> Returns void</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_buffer</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
