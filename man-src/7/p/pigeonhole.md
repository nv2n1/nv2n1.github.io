---
title: "pigeonhole(7)"
name: "pigeonhole"
section: "7"
letter: "p"
url: "/docs/linux/man/7-pigeonhole/"
description: "pigeonhole – Overview of the Pigeonhole Sieve support for Dovecot"
---

<p><b>pigeonhole</b> - Overview of the Pigeonhole Sieve support for Dovecot</p> <h2>DESCRIPTION</h2>
<p>Pigeonhole adds support for the Sieve language (RFC 5228) and the ManageSieve protocol (RFC 5804) to Dovecot (<a href="/docs/linux/man/1-dovecot/">dovecot</a>(1)).</p>
<p>In the literal sense, a pigeonhole is a a hole or recess inside a dovecot for pigeons to nest in. It is, however, also the name for one of a series of small, open compartments in a cabinet used for filing or sorting mail. As a verb, it describes the act of putting an item into one of those pigeonholes. The name &quot;Pigeonhole&quot; therefore well describes an important part of the functionality that it adds to Dovecot: sorting and filing e-mail messages.</p>
<p>The Sieve language is used to specify how e-mail needs to be processed. By writing Sieve scripts, users can customize how messages are delivered, e.g. whether they are forwarded or stored in special folders. Unwanted messages can be discarded or rejected, and, when the user is not available, the Sieve interpreter can send an automated reply. Above all, the Sieve language is meant to be simple, extensible and system independent. And, unlike most other mail filtering script languages, it does not allow users to execute arbitrary programs. This is particularly useful to prevent virtual users from having full access to the mail store. The intention of the language is to make it impossible for users to do anything more complex (and dangerous) than write simple mail filters.</p>
<p>Using the ManageSieve protocol, users can upload their Sieve scripts remotely, without needing direct filesystem access through FTP or SCP. Additionally, a ManageSieve server always makes sure that uploaded scripts are valid, preventing compile failures at mail delivery.</p>
<p>Pigeonhole provides the following items:</p> <ul> <li>The LDA Sieve plugin for Dovecot's Local Delivery Agent (LDA) (<a href="/docs/linux/man/1-dovecot-lda/">dovecot-lda</a>(1)) that facilitates the actual Sieve filtering upon delivery.</li> <li>The ManageSieve service that implements the ManageSieve protocol through which users can remotely manage Sieve scripts on the server.</li> <li>A plugin for Dovecot's <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) command line tool that adds new doveadm-sieve(1) commands for management of Sieve filtering.</li> <li>The imap-sieve plugin documentation plugin, which provides the ability to attach Sieve scripts that are run for IMAP events in their mailboxes.</li> <li>The imap-filter-sieve plugin documentation that allows refiltering mails in a mailbox using Sieve scripts.</li>
</ul> 
<p>The functionality and configuration of the LDA Sieve plugin and the ManageSieve service is described in detail in the README and INSTALL files contained in the Pigeonhole package and in sieve.</p>
<p>The following command line tools are available outside of <b>doveadm</b>:</p>
<p><a href="/docs/linux/man/1-sievec/">sievec</a>(1)</p> <p>Compiles Sieve scripts into a binary representation for later execution.</p> 

<p><a href="/docs/linux/man/1-sieve-test/">sieve-test</a>(1)</p> <p>The universal Sieve test tool for testing the effect of a Sieve script on a particular message.</p> 

<p><a href="/docs/linux/man/1-sieve-filter/">sieve-filter</a>(1)</p> <p>Filters all messages in a particular source mailbox through a Sieve script.</p> 

<p><a href="/docs/linux/man/1-sieve-dump/">sieve-dump</a>(1)</p> <p>Dumps the content of a Sieve binary file for (development) debugging purposes.</p> 
 <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dovecot/">dovecot</a>(1), <a href="/docs/linux/man/1-dovecot-lda/">dovecot-lda</a>(1), <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1), doveadm-sieve(1), <a href="/docs/linux/man/1-sieve-dump/">sieve-dump</a>(1), <a href="/docs/linux/man/1-sieve-test/">sieve-test</a>(1), <a href="/docs/linux/man/1-sieve-filter/">sieve-filter</a>(1), <a href="/docs/linux/man/1-sievec/">sievec</a>(1)</p>
<p>Additional resources:</p> <dl> 
<dt>•</dt> 
<dd>sieve</dd>
</dl>
