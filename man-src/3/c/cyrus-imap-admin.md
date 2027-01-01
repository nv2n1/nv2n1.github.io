---
title: "Cyrus::IMAP::Admin(3)"
name: "cyrus-imap-admin"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cyrus-imap-admin/"
description: "Cyrus::IMAP::Admin – Cyrus administrative interface Perl module"
---

<p>Cyrus::IMAP::Admin – Cyrus administrative interface Perl module</p> <h2>SYNOPSIS</h2>
<pre><code>  use Cyrus::IMAP::Admin;
  my $client = Cyrus::IMAP::Admin-&gt;new('mailhost'[, $flags]);
  $rc = $client-&gt;create('user.auser'[, $partition]);
  $rc = $client-&gt;delete('user.auser');
  $rc = $client-&gt;deleteacl('user.buser', 'user1', 'user2');
  %acls = $client-&gt;listacl('user.buser');
  @mailboxes = $client-&gt;list('*');
  @mailboxes = $client-&gt;list('%', 'user.');
  @mailboxes = $client-&gt;subscribed('*');
  %quota = $client-&gt;quota($root);
  ($root, %quota) = $client-&gt;quotaroot($mailbox);
  $rc = $client-&gt;rename($old, $new[, $partition]);
  $rc = $client-&gt;setacl($mailbox, $user =E&lt;gt&gt; $acl[, ...]);
  $rc = $client-&gt;setquota($mailbox, $resource =E&lt;gt&gt; $quota[, ...]);
  $rc = $client-&gt;xfer($mailbox, $server[, $partition]);</code></pre><h2>DESCRIPTION</h2>
<p>This module is a Perl interface to Cyrus administrative functions. It is used to implement Cyrus::IMAP::Admin::Shell (otherwise known as <b>cyradm</b> and also available for use in Perl administrative programs.</p> <h2>METHODS</h2>
<p>Many of the methods have a <b>cyradm</b>-compatible name and a shorter name. The shorter name is shown in the synopsis when it exists; the <b>cyradm</b>-compatible name should be reasonably obvious.</p>
<p>In general, methods return undef or empty lists on error. In some cases a method may return an empty list without an error (i.e. &quot;list&quot; of a nonexistent hierarchy), so it may be necessary to check the error state explicitly via the &quot;error&quot; method.</p>
<dl> 
<dt>new($server[, $flags])</dt> 
<dd>Instantiates a <b>cyradm</b> object. This is in fact a Cyrus::IMAP object with a few additional methods, so all Cyrus::IMAP methods are available if needed. (In particular, you will always want to use the &quot;authenticate&quot; method.)</dd> 
<dt>error</dt> 
<dd>Return the last error that occurred, or undef if the last operation was successful. This is in some cases (such as &quot;list&quot;) the only way to distinguish between a successful return of an empty list and an error return. <p>Calling &quot;error&quot; does not reset the error state, so it is legal to write:</p>  <pre>    @folders = $cyradm-&gt;list($spec);
    print STDERR &quot;Error: &quot;, $cyradm-&gt;error if $cyradm-&gt;error;
    </pre> </dd> 
<dt>createmailbox($mailbox[[, $partition], \%opts])</dt> 
 
<dt>create($mailbox[, $partition])</dt> 
<dd>Create a new mailbox on the specified or default partition.</dd> 
<dt>deletemailbox($mailbox)</dt> 
 
<dt>delete($mailbox)</dt> 
<dd>Delete a mailbox. As with <b>cyradm</b>, you will probably need to add the <b>c</b> ACL for yourself to the mailbox with &quot;setaclmailbox&quot; first.</dd> 
<dt>deleteaclmailbox($mailbox, $user[, ...])</dt> 
 
<dt>deleteacl($mailbox, $user[, ...])</dt> 
<dd>Delete one or more ACL from a mailbox.</dd> 
<dt>listaclmailbox($mailbox)</dt> 
 
<dt>listacl($mailbox)</dt> 
<dd>Returns a hash of mailbox ACLs, with each key being a Cyrus user and the corresponding value being the ACL.</dd> 
<dt>listmailbox($pattern[[, $reference], \%opts])</dt> 
 
<dt>list($pattern[[, $reference], \%opts])</dt> 
<dd>List mailboxes matching the specified pattern, starting from the specified reference. The result is a list; each element is an array containing the mailbox name, attributes, and the separator. (This interface may change.)</dd> 
<dt>listsubscribed($pattern[, $reference])</dt> 
 
<dt>subscribed($pattern[, $reference])</dt> 
<dd>Like &quot;listmailbox&quot; but only shows subscribed mailboxes.</dd> 
<dt>listquota($root)</dt> 
 
<dt>quota($root)</dt> 
<dd>Returns a hash specifying the quota for the specified quota root. Use &quot;listquotaroot&quot; to find the quota root for a mailbox.</dd> 
<dt>listquotaroot($mailbox)</dt> 
 
<dt>quotaroot($mailbox)</dt> 
<dd>Returns a list, the first element is the quota root for the mailbox and remaining elements are a hash specifying its quota.</dd> 
<dt>renamemailbox($from, $to[, $partition])</dt> 
 
<dt>rename($from, $to[, $partition])</dt> 
<dd>Renames the specified mailbox, optionally moving it to a different partition.</dd> 
<dt>setaclmailbox($mailbox, $user =&gt; $acl[, ...])</dt> 
 
<dt>setacl($mailbox, $user =&gt; $acl[, ...])</dt> 
<dd>Set ACLs on a mailbox. The ACL may be one of the special strings &quot;none&quot;, &quot;read&quot; (&quot;lrs&quot;), &quot;post&quot; (&quot;lrsp&quot;), &quot;append&quot; (&quot;lrsip&quot;), &quot;write&quot; (&quot;lrswipkxte&quot;), &quot;delete&quot; (&quot;lrxte&quot;), or &quot;all&quot; (&quot;lrswipkxte&quot;), or any combinations of the ACL codes:</dd>
</dl> <dl> 
<dt>l</dt> 
<dd>Lookup (mailbox is visible to LIST/LSUB, SUBSCRIBE mailbox)</dd> 
<dt>r</dt> 
<dd>Read (SELECT/EXAMINE the mailbox, perform STATUS)</dd> 
<dt>s</dt> 
<dd>Seen (set/clear \SEEN flag via STORE, also set \SEEN flag during <br/> APPEND/COPY/FETCH BODY[...])</dd> 
<dt>w</dt> 
<dd>Write flags other than \SEEN and \DELETED</dd> 
<dt>i</dt> 
<dd>Insert (APPEND, COPY destination)</dd> 
<dt>p</dt> 
<dd>Post (send mail to mailbox)</dd> 
<dt>k</dt> 
<dd>Create mailbox (CREATE new sub-mailboxes, parent for new mailbox in RENAME)</dd> 
<dt>x</dt> 
<dd>Delete mailbox (DELETE mailbox, old mailbox name in RENAME)</dd> 
<dt>t</dt> 
<dd>Delete messages (set/clear \DELETED flag via STORE, also set \DELETED <br/> flag during APPEND/COPY)</dd> 
<dt>e</dt> 
<dd>Perform EXPUNGE and expunge as part of CLOSE</dd> 
<dt>a</dt> 
<dd>Administer (SETACL/DELETEACL/GETACL/LISTRIGHTS)</dd>
</dl> 
<dl> 
<dt>setquota($mailbox, $resource, $quota[, ...])</dt> 
<dd>Set quotas on a mailbox. Note that Cyrus currently only defines one resource, &quot;STORAGE&quot;. As defined in RFC 2087, the units are groups of 1024 octets (i.e. Kilobytes)</dd> 
<dt>xfermailbox($mailbox, $server[, $partition])</dt> 
 
<dt>xfer($mailbox, $server[, $partition])</dt> 
<dd>Transfers (relocates) the specified mailbox to a different server.</dd>
</dl> <h2>AUTHOR</h2>
<p>Brandon S. Allbery, allbery@ece.cmu.edu</p> <h2>SEE ALSO</h2>
<p>Cyrus::IMAP Cyrus::IMAP::Shell <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/1-cyradm/">cyradm</a></b>(1), <b>imapd</b>(8).</p>
