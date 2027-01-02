---
title: "mmsg(7)"
name: "mmsg"
section: "7"
letter: "m"
url: "/docs/linux/man/7-mmsg/"
description: "mmsg – mblaze message argument syntax"
---

<p><code>mmsg</code> – mblaze message argument syntax</p> <h2>DESCRIPTION</h2>
<p>This document outlines the message syntax used by many of the utilities in the mblaze(7) message system.</p>
<p>In general, you can always specify a filename as a message, if it contains a ‘<code>/</code>’ character. (Use ‘<code>./</code>’ to prefix messages in the current directory.) You can also specify a maildir folder, which will be expanded to all messages in the cur/ directory.</p>
<p>Ranges have the format ‘<var>start</var><code>:</code><var>stop</var>’, where <var>start</var> and <var>stop</var> are one-based indexes into the sequence. Negative numbers count from the end. If <var>start</var> is the empty string, <code>1</code> will be used instead. If <var>stop</var> is the empty string, <code>-1</code> will be used instead. Thus, ‘<code>:</code>’ represents the whole sequence. If the range does not contain a ‘<code>:</code>’, it is considered to be a single message, equivalent to the range ‘<var>start</var><code>:</code><var>start</var>’ of size one. The special notation ‘<var>start</var><code>:+</code><var>n</var>’, selects <var>start</var> and the next <var>n</var> messages.</p>
<p>If the sequence is threaded, the following syntax may be used: ‘<var>msg</var><code>=</code>’ refers to the whole thread that contains <var>msg</var>. ‘<var>msg</var><code>^</code>’ refers to the parent of the message <var>msg</var> and may be repeated to refer to grandparents. ‘<var>msg</var><code>_</code>’ refers to the subthread headed by <var>msg</var> (i.e. all messages below <var>msg</var>, with more indentation).</p>
<p>The following special shortcuts may be used:</p>
<dl> 
<dt>‘<code>-</code>’</dt> 
<dd>refers to the message read directly from the standard input.</dd> 
<dt>‘<code>.</code>’</dt> 
<dd>refers to the current message. Additionally, the syntax ‘<code>.+</code><var>N</var>’ and ‘<code>.-</code><var>N</var>’ can be used to refer to messages relative to the current message.</dd> 
<dt>‘<code>+</code>’</dt> 
<dd>refers to the next message (like ‘<code>.+1</code>’)</dd> 
<dt>‘<code>.-</code>’</dt> 
<dd>refers to the previous message (like ‘<code>.-1</code>’)</dd> 
<dt>‘<code>$</code>’</dt> 
<dd>refers to the last message (like ‘<code>-1</code>’)</dd> 
<dt>‘<code>^</code>’</dt> 
<dd>refers to the current parent message (like ‘<code>.^</code>’)</dd> 
<dt>‘<code>=</code>’</dt> 
<dd>refers to the current thread (like ‘<code>.=</code>’)</dd> 
<dt>‘<code>_</code>’</dt> 
<dd>refers to the current subthread (like ‘<code>._</code>’)</dd>
</dl> <h2>SEE ALSO</h2>
<p>mblaze(7)</p> <h2>AUTHORS</h2>
<p>Leah Neukirchen &lt;<a href="mailto:leah@vuxu.org">leah@vuxu.org</a>&gt;</p>
