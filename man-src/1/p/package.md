---
title: "package(1)"
name: "package"
section: "1"
letter: "p"
url: "/docs/linux/man/1-package/"
description: "package – register package user via mailagent"
---

<p>package – register package user via mailagent</p> <h2>SYNOPSIS</h2>
<pre><code>package address system version patchlevel [ mailpatches | notifypatches ]</code></pre><h2>DESCRIPTION</h2>
<p>This command is not intended to be run directly by a user, but may appear in any mail whose subject is set to <i>Command</i>. Such mail will be processed by the <i>mailagent</i>(1), which will extract all lines beginning with <i>@SH</i>, which may specify this command. The mailagent first sets environment variables that will be used by the command.</p>
<p><i>Package</i> is used to notify the author of a package about its users. It is normally generated automatically by the MailAuthor.U unit when the user runs <i>Configure</i>.</p>
<p>If the <i>patchlevel</i> specified is not the latest for that <i>system</i> and <i>version</i>, mail is immediately sent suggesting that they upgrade and remindng them how to request the latest patches.</p>
<p>The final parameter, if included may be set to <i>mailpatches</i> to specify that the user would like to have future patches mailed to them, or <i>notifypatches</i> to specify that a mail notification of future patches should be sent, rather than the entire patch.</p>
<p>The user's <i>address</i> and notification request are saved in the file <i>users</i> in the package's directory.</p>
<p><i>Package</i> performs an approximate address match in order to avoid duplicate entries. Whenever this elimination occurs, a warning message is issued in the logfile. Two addresses will be said equivalent if one of them has an added machine name or if they are really equal. Therefore, the following addresses are equivalent:</p>

<pre>ram@acri.fr
ram@main.acri.fr

</pre><p>whereas the following two are <i>not</i> equivalent, unfortunately:</p>
<pre>ram@acri.acri.fr
ram@main.acri.fr

</pre><p>When a user is asking to be left alone, it is important to let him know if the request failed, because he will be annoyed when the next set of patches is issued and he still gets them despite his previous request. Therefore, if no approximate match occurs, a warning message is sent back, with a list of addresses that are <i>close</i> to his own e-mail address, but not equivalent. Fortunately, the following addresses are considered close:</p>
<pre>ram@acri.fr
ram@somewhere.com
raphael@main.acri.fr
manfredi@acri.acri.fr

</pre><p>because they either have the same login (important when someone changes company) or share the same domain or sub-domain part.</p><p>In order to edit the <i>users</i> file, the <i>edusers</i> script should be used. For one thing, it will let you edit the <i>users</i> file from whatever package you name in the command line, but it will also properly lock the file so that the execution of <i>package</i> will stall for the duration of the manual edition (provided you have a strict locking policy defined in your <i>~/.mailagent</i> configuration file).</p> <h2>FORWARDING</h2>
<p><i>Package</i> supports command forwarding as described in the <i>mailhelp</i>(1) page.</p> <h2>FILES</h2>
<dl> 
<dt>~/.mailagent</dt> 
<dd>configuration file for mailagent.</dd> 
<dt>System/users</dt> 
<dd>list of users of that system.</dd>
<dd>This file consists of single line records, one for each registered user. Each record consists of three tab-separated fields. <p>The first field indicates the level of updates requested by the user by a single letter as follows:</p> </dd></dl> <dl> 
<dt><b>M</b></dt> 
<dd>Mail future patches directly to the user when they are issued.</dd> 
<dt><b>N</b></dt> 
<dd>Notify the user of future patches.</dd> 
<dt><b>U</b></dt> 
<dd>The users chose to let the author know that they have tried the program, but does not wish to know about future updates.</dd> 
<dt><b>L</b></dt> 
<dd>The user is no longer interested in the program and wants to be left alone.</dd>
<dd>The second field is their last notified patch level, or a dash (<b>-</b>) if it is not known.  </dd> 
 
<dd>The third field is the user's Email address.</dd></dl>
<dl> 
<dt>Log/agentlog</dt> 
<dd>mailagent's log file</dd>
</dl> <h2>AUTHORS</h2>
<p>Graham Stoney &lt;greyham@research.canon.oz.au&gt; <br/> Raphael Manfredi &lt;Raphael_Manfredi@pobox.com&gt; (minor enhancements)</p> <h2>SEE ALSO</h2>
<p>edusers(1), mailagent(1), metaconfig(1).</p>
