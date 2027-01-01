---
title: "qualification(5)"
name: "qualification"
section: "5"
letter: "q"
url: "/docs/linux/man/5-qualification/"
description: "qualification – User's guide to name qualification"
---

<p>qualification – User's guide to name qualification</p>
 <h2>OVERVIEW</h2>
<p><b>Qualification</b> means conversion of a short host name that you type, such as <i>cheetah</i>, into a complete (``fully qualified'') domain name, such as <i>cheetah.heaven.af.mil</i>.</p>
<p>This page explains the djbdns qualification procedure. These rules are followed by the <i>dns_ip4_qualify</i> library routine in djbdns, and by programs that use the <b>dns_ip4_qualify</b>(3) routine.</p>
 <h2>Rewriting instructions</h2>
<p>Normally the djbdns qualification procedure follows instructions listed in <i>/etc/dnsrewrite</i>, a file created by your system administrator. You can override <i>/etc/dnsrewrite</i> by creating your own file and setting the <i>$DNSREWRITEFILE</i> environment variable to the name of that file.</p>
<p>Sample instructions:</p>
<p> <br/> # anything.local -&gt; me <br/> -.local:me <br/> # me -&gt; 127.0.0.1 <br/> =me:127.0.0.1 <br/> # any.name.a -&gt; any.name.af.mil <br/> *.a:.af.mil <br/> # any-name-without-dots -&gt; any-name-without-dots.heaven.af.mil <br/> ?:.heaven.af.mil <br/> # remove trailing dot <br/> *.:</p>
<p>Instructions are followed in order, each at most once. There are four types of instructions:</p>
<dl> 
<dt>=<i>post:<i>new</i></i></dt> 
<dd>means that the host name <i>post</i> is replaced by <i>new</i>.</dd> 
<dt>*<i>post:<i>new</i></i></dt> 
<dd>means that any name of the form <i>prepost</i> is replaced by <i>prenew</i>.</dd> 
<dt>?<i>post:<i>new</i></i></dt> 
<dd>means that any name of the form <i>prepost</i>, where <i>pre</i> does not contain dots or brackets, is replaced by <i>prenew</i>.</dd> 
<dt>-<i>post:<i>new</i></i></dt> 
<dd>means that any name of the form <i>prepost</i> is replaced by <i>new</i>.  </dd>
</dl> <h2>Searching</h2>
<p>The djbdns qualification procedure can search through DNS for several possible qualifications of a name. For example, the name</p>
<p>cheetah+.heaven.af.mil+.af.mil</p>
<p>is qualified as <i>cheetah.heaven.af.mil</i> if that name has IP addresses listed in DNS, or <i>cheetah.af.mil</i> otherwise.</p>
<p>In general, <i>x</i>+<i>y1</i>+<i>y2</i>+<i>y3</i> is qualified as <i>xy1</i> if <i>xy1</i> has IP addresses listed in DNS; otherwise, as <i>xy2</i> if <i>xy2</i> has IP addresses listed in DNS; otherwise, as <i>xy3</i>. You can list any number of +'s.</p>
<p>Searching is applied after rewriting, so you can use a rewriting instruction such as</p>
<p>?:+.heaven.af.mil+.af.mil</p>
<p>to have <i>lion</i> qualified as <i>lion.heaven.af.mil</i> or <i>lion.af.mil</i>, and <i>tiger</i> qualified as <i>tiger.heaven.af.mil</i> or <i>tiger.af.mil</i>, and so on.</p>
<p>Searching is generally not a recommended feature. If you rely on <i>gw</i> being qualified as <i>gw.af.mil</i>, and someone suddenly adds a new <i>gw.heaven.af.mil</i>, you'll end up talking to the wrong host. It's better to rely on syntactic rules that you control.</p>
 <h2>Compatibility mechanisms</h2>
<p>If the rewriting-instructions file does not exist, the djbdns qualification procedure looks for a local domain name in three places:</p>
<dl> 
<dt>1.</dt> 
<dd>the <i>$LOCALDOMAIN</i> environment variable, if it is set; or</dd> 
<dt>2.</dt> 
<dd>the first <i>domain</i> or <i>search</i> line in <i>/etc/resolv.conf</i>, if <i>/etc/resolv.conf</i> exists and has such a line; or</dd> 
<dt>3.</dt> 
<dd>everything after the first dot in the system's hostname.</dd>
</dl>
<p>It then creates rewriting instructions of the form</p>
<p> <br/> ?:.<i>domain</i> <br/> *.:</p>
<p>so that .<i>domain</i> is added to any name without dots or brackets.</p>
<p>You can specify searching in <i>$LOCALDOMAIN</i> by using several domain names separated by spaces. Your system administrator can specify searching in <i>/etc/resolv.conf</i> by putting several domains on a <i>search</i> line.</p>
 <h2>Compatibility notes</h2>
<p>Different DNS client programs use different qualification procedures. Two major differences between the djbdns qualification procedure and other qualification procedures:</p>
<dl> 
 
<dd>Most programs use only <i>/etc/resolv.conf</i>. They don't know anything about <i>/etc/dnsrewrite</i> and <i>$DNSREWRITEFILE</i>.</dd> 
 
<dd>Most long-running programs don't notice changes in <i>/etc/resolv.conf</i>; they read <i>/etc/resolv.conf</i> when they start, and they don't reread it until they are restarted. In contrast, the djbdns qualification procedure checks for changes every 10 minutes or 10000 uses.</dd>
</dl>
<p>Two minor differences:</p>
<dl> 
 
<dd>Some programs interpret a <i>domain</i> line in <i>/etc/resolv.conf</i> as specifying a search list consisting of various suffixes of the domain.</dd> 
 
<dd>Many programs will search the local domain for names <i>with</i> dots.</dd>
</dl>
<p>If you want the local domain searched for names with dots, you can set it up with rewriting:</p>
<p> <br/> # aol.com -&gt; aol.com or aol.com.heaven.af.mil <br/> *:++.heaven.af.mil <br/> # but skip directly to heaven.af.mil if no dots <br/> ?++.heaven.af.mil:.heaven.af.mil</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dnsipq/">dnsipq</a>(1)</p>
<p>http://cr.yp.to/djbdns.html</p>
