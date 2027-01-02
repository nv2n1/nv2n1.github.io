---
title: "maildiracl(1)"
name: "maildiracl"
section: "1"
letter: "m"
url: "/docs/linux/man/1-maildiracl/"
description: "maildiracl – manage access control lists"
---

<p>maildiracl – manage access control lists</p> <h2>SYNOPSIS</h2>
<p>maildiracl {-reset} {maildir}</p><p>maildiracl {-list} {maildir} {INBOX[.folder]}</p><p>maildiracl {-set} {maildir} {INBOX[.folder]} {[-]identifier} {[+/-]rights}</p><p>maildiracl {-delete} {maildir} {INBOX[.folder]} {[-]identifier}</p><p>maildiracl {-compute} {maildir} {INBOX[.folder]} {identifier...}</p><h2>DESCRIPTION</h2>
<p><b>maildiracl</b> manages “access control lists” (or ACLs) of the Courier IMAP server maildir folders. Access control lists are used primarily to provide fine-grained control for accessing virtual shared folders via IMAP.</p>

<p><br/>
<b>Note</b>
</p><p>The Courier IMAP server server implements two types of shared folders: filesystem permission-based shared folders, as well as virtual shared folders based on IMAP access control lists. Use the <b>maildiracl</b> command to set up access control lists for virtual shared folders. Use the <b></b><b><a href="/docs/linux/man/1-maildirmake/">maildirmake</a></b>(1)[1], command to implement shared folders based on filesystem permissions.</p>
<p>See the Courier IMAP server documentation for additional information on setting up virtual shared folders.</p>
 <h3>ACL overview</h3>
<p>ACLs provide a fine-grained mechanism for controlling access to shared folders. ACLs may be used to specify, for example, that user1 may only open and read the messages in the folder; and user2 can not only do that, but also delete messages, and create subfolders.</p>
<p>Each folder maintains its own individual access control list, that specifies who can do what to the folder. An ACL is a list of “identifier” and “rights” pairs. Each “identifier” and “rights” pair means that an entity called “identifier” (using the UTF-8 character set) is allowed to do “rights” on this folder. “rights” consists of one or more letters, each letter signifies a particular action:</p>
<p>a</p>
<p><i>identifier</i> may modify this folder's ACLs.</p>
<p>c</p>
<p><i>identifier</i> may create subfolders of this folder (this includes renaming another folder as this folder's subfolders).</p>
<p>e</p>
<p><i>identifier</i> may remove deleted messages from this folder.</p>
<p>i</p>
<p><i>identifier</i> may add messages to this folder (either uploading them one by one, or copying messages from another folder).</p>
<p>l</p>
<p><i>identifier</i> may actually see that this folder exists. If <i>identifier</i> does not have the “l” right on this folder, the folder is effectively invisible to <i>identifier</i>.</p>
<p>r</p>
<p><i>identifier</i> may open this folder. Note that if <i>identifier</i> knows the name of this folder, it can open it even if <i>identifier</i> does not the “l” right on this folder.</p>
<p>s</p>
<p><i>identifier</i> may mark messages in this folder as seen, or unseen.</p>
<p>t</p>
<p><i>identifier</i> may mark messages in this folder as deleted, or undeleted.</p>
<p>w</p>
<p><i>identifier</i> may change other status flags of messages in this folder. May also add or remove custom keywords on individual messages.</p>
<p>x</p>
<p><i>identifier</i> may delete this folder (which includes renaming this folder as another mailbox's subfoler.</p>
<p><b>Negative rights</b></p> <p>An ACL entry of “-identifier” and “rights” is called a “negative right”, which explicitly removes “rights” from “identifier”. More than one “identifier” is usually used to determine the actual rights someone has for the given folder. The actual access rights are determined by taking all rights from all applicable <i>identifier</i>, than subtracting any negative rights, as specified in the following section.</p> <p><b>Identifiers</b></p> <p>Access rights on a given folder are computed by obtained the rights on the following identifiers, then subtracting the negative rights on the same identifiers:</p>
<p>owner</p>
<p>The owner of the maildir containing this folder. The maildir's INBOX's ACL defaults to all rights for its owner. A new folder's ACL is the same as its parent's ACL. In all cases, trying to remove the “a” right from the owner (either directly or using a negative right) results in an error.</p>
<p>anyone</p>
<p>This identifier refers literally to every userid. The associated rights (or negative rights) are always used.</p>
<p>anonymous</p>
<p>This is a synonym from “anyone”.</p>
<p>user=<i>loginid</i></p>
<p>Rights (or negative rights) for IMAP account “loginid”.</p>
<p><br/>
<b>Note</b>
<br/>
“loginid” is what's logged to syslog after a succesful login. In some situations “loginid” is not exactly the actual login ID used by the IMAP client.</p> <p>group=<i>name</i></p>
<p>Rights (or negative rights) for account group “name”. Access rights are granted to an account group as a whole. The account options feature of the Courier Authentication Library specifies which account belongs to which account group. See courier-authlib's documentation for more information.</p>
<p>administrators</p>
<p>This is an alias for “group=administrators”. Accounts that are members of an account group called “administrators” are considered administrative accounts, and automatically receive all access rights on all accessible folders.</p>
<p>Consider the following access control list:</p>
 <pre>owner          aceilrstwx
anyone         lr
user=john      w
-user=mary     r
administrators aceilrstwx</pre> <p>This access control list specifies that the folder's owner has complete control over the mailbox (as well as the administrators, which have complete access to every folder); everyone else can see it and open it, except for “mary” who can see that the mailbox exists, but can't open it; additionally, “john” can change the status and keywords of individual messages (but not mark them as deleted/undeleted or seen/unseen, which requires additional rights).</p> <h2>OPTIONS</h2>
<p><b>maildiracl -reset </b><b></b><i>maildir</i></p>
<p>This command resets access control lists in <i>maildir</i> which as a path to a maildir. Under certain conditions, the files where a folder's ACLs are saved may continue to exist after the folder is removed. The -reset options goes through <i>maildir</i> and removes all stale ACL files for removed folders.</p>

<p><br/>
<b>Note</b>
</p><p>The Courier IMAP server normally performs this maintenance function automatically. It is not necessary to run this command under normal conditions.</p>
 <p><b>maildiracl -list</b> <b></b><b></b><i>maildir</i><b></b> <b></b><b></b><i>folder</i><b></b> <b></b></p>
<p>This command lists the access control lists set for <i>folder</i>. <i>folder</i> must be either “INBOX” or “INBOX.folder.subfolder”, which is the same naming convention for the Courier IMAP server.</p>
<p><b>maildiracl -set</b> <b></b><b></b><i>maildir</i><b></b> <b></b><b></b><i>folder</i><b></b> <b></b><b></b><i>identifier</i><b></b> <b></b><b></b><i>rights</i></p>
<p>Puts <i>identifier</i> (which may begin with a minus sign to specify a negative right) and <i>rights</i> in <i>folder</i>'s access control list. Existing rights for <i>identifier</i> (or <i>identifier</i>) are replaced by <i>rights</i> unless “rights” begins with “+” or “-”, which modifies the existing rights by adding or removing from them accordingly. Some examples:</p>
 <pre>maildiracl -set /home/user1/Maildir INBOX.Sent user=john lr
maildiracl -set /home/user2/Maildir INBOX.Notes anyone -r
maildiracl -set /home/user3/Maildir INBOX.Private -user=tom +r</pre> 
<p><br/>
<b>Note</b>
</p><p>Observe that the last command <i>revokes</i> the “r” right from “tom”, by adding it as a negative right.</p>
 <p><b>maildiracl -delete</b> <b></b><b></b><i>maildir</i><b></b> <b></b><b></b><i>folder</i><b></b> <b></b><b></b><i>identifier</i></p>
<p>This command removes <i>identifier</i> from <i>folder</i>'s access control list, if it exists. Use “-<i>identifier</i>” to remove negative rights.</p>
<p><b>maildiracl -compute</b> <b></b><b></b><i>maildir</i><b></b> <b></b><b></b><i>folder</i><b></b> <b>[</b><b></b><i>identifier</i><b>]+</b></p>
<p>This command takes a list of one or more <i>identifier</i>s. All access rights for the <i>identifier</i>s are combined together, then any appropriate negative rights are removed, and the result is printed on standard output. Use the following procedure to compute access rights the same way as they are computed by the Courier IMAP server:</p>
 <pre>maildiracl -compute /home/tom46/Maildir INBOX.Sent owner user=tom46</pre> <p>This command computes access rights “tom46” has on his own folder.</p>
 <pre>maildiracl -compute /home/john34/Maildir INBOX.Public user=tom46</pre> <p>This command computes access rights “tom46” has on “john34”'s folder.</p> <h2>IRREVOCABLE ACCESS RIGHTS</h2>
<p>The owner of the mailbox must always have the “a” amd “l” access rights. The administrators group must always have all access rights to all folders. Attempts to set access control lists, that do not include these minimum access rights, will be rejected.</p> <h2>BUGS</h2>
<p>All identifiers are specified using the UTF-8 character set.</p>
<p>All non-Latin letters in folder names are specified using the modified-UTF7 coding as used in IMAP.</p>
<p>This implementation of access control lists is based on version 2 (or “ACL2”) of IMAP access control lists, which is a work-in-progress. The existing IMAP ACL, <b>RFC 2086</b>[2] is transparently implemented inside the ACL2 model.</p>
<p>If history's of any guidance, ACL2 is subject to change at any time. Be sure to check the release notes when upgrading to a newer version of this software. The “ACL overview” portion of this manual page is a <i>very</i> brief summary of ACL2, which leaves out optional parts of ACL2 that are not implemented.</p> <h2>SEE ALSO</h2>
<p><b></b><b><a href="/docs/linux/man/1-maildirmake/">maildirmake</a></b>(1)[1], <b></b><b><a href="/docs/linux/man/1-maildirkw/">maildirkw</a></b>(1)[3],</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b><a href="/docs/linux/man/1-maildirmake/">maildirmake</a></b>(1)</dd>
</dl>
<p>http://www.courier-mta.org/maildirmake.html</p>
<dl> 
<dt> 2.</dt> 
<dd>RFC 2086</dd>
</dl>
<p>http://www.rfc-editor.org/rfc/rfc2086.txt</p>
<dl> 
<dt> 3.</dt> 
<dd><b><a href="/docs/linux/man/1-maildirkw/">maildirkw</a></b>(1)</dd>
</dl>
<p>http://www.courier-mta.org/maildirkw.html</p>
