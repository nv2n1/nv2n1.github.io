---
title: "mblaze(7)"
name: "mblaze"
section: "7"
letter: "m"
url: "/docs/linux/man/7-mblaze/"
description: "mblaze – introduction to the mblaze message system"
---

<p><code>mblaze</code> – introduction to the mblaze message system</p> <h2>DESCRIPTION</h2>
<p>The <code>mblaze</code> message system is a set of Unix utilities for processing and interacting with mail messages which are stored in maildir folders.</p>
<p>Its design is roughly inspired by MH, the RAND Message Handling System, but it is a complete implementation from scratch.</p>
<p><code>mblaze</code> consists of these Unix utilities that each do one job:</p>

<dl> 
<dt>maddr(1)</dt> 
<dd>extract mail addresses from messages</dd> 
<dt>magrep(1)</dt> 
<dd>search messages matching a pattern</dd> 
<dt>mbnc(1)</dt> 
<dd>bounce messages</dd> 
<dt>mcom(1)</dt> 
<dd>compose and send messages</dd> 
<dt>mdeliver(1)</dt> 
<dd>deliver messages or import mbox file</dd> 
<dt>mdirs(1)</dt> 
<dd>list maildir folders, recursively</dd> 
<dt>mexport(1)</dt> 
<dd>export messages as mbox file</dd> 
<dt>mflag(1)</dt> 
<dd>manipulate maildir message flags</dd> 
<dt>mflow(1)</dt> 
<dd>reflow format=flowed plain text messages</dd> 
<dt>mfwd(1)</dt> 
<dd>forward messages</dd> 
<dt>mgenmid(1)</dt> 
<dd>generate a Message-ID</dd> 
<dt><a href="/docs/linux/man/1-mhdr/">mhdr</a>(1)</dt> 
<dd>print message headers</dd> 
<dt>minc(1)</dt> 
<dd>incorporate new messages</dd> 
<dt>mless(1)</dt> 
<dd>conveniently read messages in <a href="/docs/linux/man/1-less/">less</a>(1)</dd> 
<dt>mlist(1)</dt> 
<dd>list and filter messages</dd> 
<dt>mmime(1)</dt> 
<dd>create MIME messages</dd> 
<dt>mmkdir(1)</dt> 
<dd>create new maildir folders</dd> 
<dt>mpick(1)</dt> 
<dd>advanced message filter</dd> 
<dt>mrefile(1)</dt> 
<dd>move or copy messages between maildir folders</dd> 
<dt>mrep(1)</dt> 
<dd>reply to messages</dd> 
<dt>mscan(1)</dt> 
<dd>generate one-line message summaries</dd> 
<dt>msed(1)</dt> 
<dd>manipulate message headers</dd> 
<dt>mseq(1)</dt> 
<dd>manipulate message sequences</dd> 
<dt>mshow(1)</dt> 
<dd>render messages and extract MIME parts</dd> 
<dt><a href="/docs/linux/man/1-msort/">msort</a>(1)</dt> 
<dd>sort messages</dd> 
<dt>mthread(1)</dt> 
<dd>arrange messages into discussions</dd>
</dl>
<p><code>mblaze</code> is a classic command line MUA and has no features for receiving or transferring messages; you can operate on messages in a local maildir spool, or fetch your messages using fdm(1), <a href="/docs/linux/man/1-getmail/">getmail</a>(1), <a href="/docs/linux/man/1-offlineimap/">offlineimap</a>(1), or similar utilities, and send it using dma(8), <a href="/docs/linux/man/1-msmtp/">msmtp</a>(1), sendmail(8), as provided by OpenSMTPD, Postfix, or similar.</p>
<p><code>mblaze</code> operates directly on maildir folders and doesn't use its own caches or databases. There is no setup needed for many uses. All utilities have been written with performance in mind. Enumeration of all messages in a maildir is avoided unless necessary, and then optimized to limit syscalls. Parsing message metadata is optimized to limit I/O requests. Initial operations on a large maildir may feel slow, but as soon as they are in the file system cache, everything is blazingly fast. The utilities are written to be memory efficient (i.e. not wasteful), but whole messages are assumed to fit into RAM easily (one at a time).</p>
<p><code>mblaze</code> has been written from scratch and is now well tested, but it is not 100% RFC-conforming (which is neither worth it, nor desirable). There may be issues with very old, nonconforming, messages.</p>
<p><code>mblaze</code> is written in portable C, using only POSIX functions (apart from a tiny Linux-only optimization), and has no external dependencies. It supports MIME and more than 7-bit messages (everything the host <a href="/docs/linux/man/3-iconv/">iconv</a>(3) can decode). It assumes you work in a UTF-8 environment. <code>mblaze</code> works well with other Unix utilities such as <a href="/docs/linux/man/1-mairix/">mairix</a>(1), mu(1), or <a href="/docs/linux/man/1-offlineimap/">offlineimap</a>(1).</p> <h2>EXAMPLES</h2>
<p><code>mblaze</code> utilities are designed to be composed together in a pipe. They are suitable for interactive use and for scripting, and integrate well into a Unix workflow.</p>
<p>For example, you could decide you want to look at all unseen messages in your INBOX, oldest first.</p>
<p><code>mlist -s ~/Maildir/INBOX | msort -d | mscan</code></p>
<p>To operate on a set of messages in multiple steps, you can save it as a sequence, e.g. add a call to ‘<code>mseq -S</code>’ to the above command:</p>
<p><code>mlist -s ~/Maildir/INBOX | msort -d | mseq -S | mscan</code></p>
<p>Now mscan will show message numbers and you could look at the first five messages at once, for example:</p>
<p><code>mshow 1:5</code></p>
<p>Likewise, you could decide to incorporate (by moving from new to cur) all new messages in all folders, thread it and look at it interactively:</p>
<p><code>mdirs ~/Maildir | xargs minc | mthread | mless</code></p>
<p>Or you could list the attachments of the 20 largest messages in your INBOX:</p>
<p><code>mlist ~/Maildir/INBOX | msort -S | tail -20 | mshow -t</code></p>
<p>Or apply the patches from the current message:</p>
<p><code>mshow -O. '*.diff' | patch</code></p>
<p>As usual with pipes, the sky is the limit.</p> <h2>CONCEPTS</h2>
<p><code>mblaze</code> deals with messages (which are files), folders (which are maildir folders), sequences (which are newline-separated lists of messages, possibly saved on disk in ${MBLAZE:-$HOME/.mblaze}/seq), and the current message (kept as a symlink in ${MBLAZE:-$HOME/.mblaze}/cur).</p>
<p>Messages in the saved sequence can be referred to using special syntax as explained in mmsg(7).</p>
<p>Many utilities have a default behavior when used interactively from a terminal (e.g. operate on the current message or the current sequence). For scripting, you must make these arguments explicit.</p>
<p>For configuration, see mblaze-profile(5).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mailx/">mailx</a>(1), mblaze-profile(5), <a href="/docs/linux/man/7-nmh/">nmh</a>(7)</p> <h2>AUTHORS</h2>
<p>Leah Neukirchen &lt;<a href="mailto:leah@vuxu.org">leah@vuxu.org</a>&gt;</p>
<p>There is a mailing list available at <a href="mailto:mblaze@googlegroups.com">mblaze@googlegroups.com</a> (to subscribe, send a message to <a href="mailto:mblaze+subscribe@googlegroups.com">mblaze+subscribe@googlegroups.com</a>); archives are available at <a href="https://inbox.vuxu.org/mblaze/">https://inbox.vuxu.org/mblaze/</a>. There also is an IRC channel <code>#vuxu</code> on irc.freenode.net. Please report security-related bugs directly to the author.</p> <h2>LICENSE</h2>
<p><code>mblaze</code> is in the public domain.</p>
<p>To the extent possible under law, the creator of this work has waived all copyright and related or neighboring rights to this work.</p>
<p><a href="http://creativecommons.org/publicdomain/zero/1.0/">http://creativecommons.org/publicdomain/zero/1.0/</a></p>
