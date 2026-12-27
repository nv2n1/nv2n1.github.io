---
title: "gitprotocol-common(5)"
name: "gitprotocol-common"
section: "5"
letter: "g"
url: "/docs/linux/man/5-gitprotocol-common/"
description: "gitprotocol-common – Things common to various protocols"
---

<p>gitprotocol-common – Things common to various protocols</p> <h2>SYNOPSIS</h2>
<pre><code>&lt;over-the-wire-protocol&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This document defines things common to various over-the-wire protocols and file formats used in Git.</p> <h2>ABNF NOTATION</h2>
<p>ABNF notation as described by RFC 5234 is used within the protocol documents, except the following replacement core rules are used:</p>
 <pre>  HEXDIG    =  DIGIT / &quot;a&quot; / &quot;b&quot; / &quot;c&quot; / &quot;d&quot; / &quot;e&quot; / &quot;f&quot;</pre> 
<p>We also define the following common rules:</p>
 <pre>  NUL       =  %x00
  zero-id   =  40*&quot;0&quot;
  obj-id    =  40*(HEXDIGIT)
  refname  =  &quot;HEAD&quot;
  refname /=  &quot;refs/&quot; &lt;see discussion below&gt;</pre> 
<p>A refname is a hierarchical octet string beginning with &quot;refs/&quot; and not violating the <i>git-check-ref-format</i> command’s validation rules. More specifically, they:</p>

<p>1.They can include slash <b>/</b> for hierarchical (directory) grouping, but no slash-separated component can begin with a dot ..</p>

<p>2.They must contain at least one <b>/</b>. This enforces the presence of a category like <b>heads/</b>, <b>tags/</b> etc. but the actual names are not restricted.</p>

<p>3.They cannot have two consecutive dots .. anywhere.</p>

<p>4.They cannot have ASCII control characters (i.e. bytes whose values are lower than \040, or \177 <b>DEL</b>), space, tilde <b>~</b>, caret <b>^</b>, colon <b>:</b>, question-mark ?, asterisk <b>*</b>, or open bracket [ anywhere.</p>

<p>5.They cannot end with a slash <b>/</b> or a dot ..</p>

<p>6.They cannot end with the sequence <b>.lock</b>.</p>

<p>7.They cannot contain a sequence <b>@</b>{.</p>

<p>8.They cannot contain a <b>\\</b>.</p> <h2>PKT-LINE FORMAT</h2>
<p>Much (but not all) of the payload is described around pkt-lines.</p>
<p>A pkt-line is a variable length binary string. The first four bytes of the line, the pkt-len, indicates the total length of the line, in hexadecimal. The pkt-len includes the 4 bytes used to contain the length’s hexadecimal representation.</p>
<p>A pkt-line MAY contain binary data, so implementors MUST ensure pkt-line parsing/formatting routines are 8-bit clean.</p>
<p>A non-binary line SHOULD BE terminated by an LF, which if present MUST be included in the total length. Receivers MUST treat pkt-lines with non-binary data the same whether or not they contain the trailing LF (stripping the LF if present, and not complaining when it is missing).</p>
<p>The maximum length of a pkt-line’s data component is 65516 bytes. Implementations MUST NOT send pkt-line whose length exceeds 65520 (65516 bytes of payload + 4 bytes of length data).</p>
<p>Implementations SHOULD NOT send an empty pkt-line (&quot;0004&quot;).</p>
<p>A pkt-line with a length field of 0 (&quot;0000&quot;), called a flush-pkt, is a special case and MUST be handled differently than an empty pkt-line (&quot;0004&quot;).</p>
 <pre>  pkt-line     =  data-pkt / flush-pkt
  data-pkt     =  pkt-len pkt-payload
  pkt-len      =  4*(HEXDIG)
  pkt-payload  =  (pkt-len - 4)*(OCTET)
  flush-pkt    = &quot;0000&quot;</pre> 
<p>Examples (as C-style strings):</p>
 <pre>  pkt-line          actual value
  ---------------------------------
  &quot;0006a\n&quot;         &quot;a\n&quot;
  &quot;0005a&quot;           &quot;a&quot;
  &quot;000bfoobar\n&quot;    &quot;foobar\n&quot;
  &quot;0004&quot;            &quot;&quot;</pre>  <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
