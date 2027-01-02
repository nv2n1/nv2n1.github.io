---
title: "pts(1)"
name: "pts"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pts/"
description: "pts – Introduction to the pts command suite"
---

<p>pts – Introduction to the pts command suite</p> <h2>DESCRIPTION</h2>
<p>The commands in the <b>pts</b> command suite are the administrative interface to the Protection Server, which runs on each database server machine in a cell and maintains the Protection Database. The database stores the information that AFS uses to augment and refine the standard UNIX scheme for controlling access to files and directories.</p>
<p>Instead of relying only on the mode bits that define access rights for individual files, AFS associates an access control list (ACL) with each directory. The ACL lists users and groups and specifies which of seven possible access permissions they have for the directory and the files it contains. (It is still possible to set a directory or file's mode bits, but AFS interprets them in its own way; see the chapter on protection in the <i>OpenAFS Administration Guide</i> for details.)</p>
<p>AFS enables users to define groups in the Protection Database and place them on ACLs to extend a set of rights to multiple users simultaneously. Groups simplify administration by making it possible to add someone to many ACLs by adding them to a group that already exists on those ACLs. Machines can also be members of a group, so that users logged into the machine automatically inherit the permissions granted to the group.</p>
<p>There are several categories of commands in the pts command suite:</p>
<ul> <li>Commands to create and remove Protection Database entries: <b>pts creategroup</b>, <b>pts createuser</b>, and <b>pts delete</b>.</li> <li>Commands to administer and display group membership: <b>pts adduser</b>, <b>pts listowned</b>, <b>pts membership</b>, and <b>pts removeuser</b>.</li> <li>Commands to administer and display properties of user and group entries other than membership: <b>pts chown</b>, <b>pts examine</b>, <b>pts listentries</b>, <b>pts rename</b>, and <b>pts setfields</b>.</li> <li>Commands to set and examine the counters used when assigning IDs to users and groups: <b>pts listmax</b> and <b>pts setmax</b>.</li> <li>Commands to run commands interactively: <b>pts interactive</b>, <b>pts sleep</b>, and <b>pts quit</b>.</li> <li>A command to run commands from a file: <b>pts source</b>.</li> <li>Commands to obtain help: <b>pts apropos</b> and <b>pts help</b>.</li> <li>A command to display the OpenAFS command suite version: <b>pts version</b>.</li>
</ul> <h2>OPTIONS</h2>
<p>The following arguments and flags are available on many commands in the <b>pts</b> suite. The reference page for each command also lists them, but they are described here in greater detail.</p>
<dl> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. It is acceptable to abbreviate the cell name to the shortest form that distinguishes it from the other entries in the <i>/etc/openafs/CellServDB</i> file on the local machine. If the <b>-cell</b> argument is omitted, the command interpreter determines the name of the local cell by reading the following in order:</dd>
</dl> <ul> <li>The value of the AFSCELL environment variable.</li> <li>The local <i>/etc/openafs/ThisCell</i> file.</li> <li>The local <i>/etc/openafs/server/ThisCell</i> file.</li>
</ul> <p>Do not combine the <b>-cell</b> and <b>-localauth</b> options. A command on which the <b>-localauth</b> flag is included always runs in the local cell (as defined in the server machine's local <i>/etc/openafs/server/ThisCell</i> file), whereas a command on which the <b>-cell</b> argument is included runs in the specified foreign cell.</p> <dl> 
<dt><b>-config</b> &lt;<i>config directory</i>&gt;</dt> 
<dd>The location of the directory to use to obtain configuration information, including the CellServDB. This is primarily provided for testing purposes. If the <b>-config</b> and <b>-localauth</b> arguments are omitted, the command interpreter searches for the configuration information in the following order:</dd>
</dl> <ul> <li>The <i>/etc/openafs</i> directory.</li> <li>The <i>/etc/openafs/server</i> directory.</li>
</ul> 
<dl> 
<dt><b>-force</b></dt> 
<dd>Enables the command to continue executing as far as possible when errors or other problems occur, rather than halting execution immediately. Without it, the command halts as soon as the first error is encountered. In either case, the <b>pts</b> command interpreter reports errors at the command shell. This flag is especially useful if the issuer provides many values for a command line argument; if one of them is invalid, the command interpreter continues on to process the remaining arguments.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints a command's online help message on the standard output stream. Do not combine this flag with any of the command's other options; when it is provided, the command interpreter ignores all other options, and only prints the help message.</dd> 
<dt><b>-noauth</b></dt> 
<dd>Establishes an unauthenticated connection to the Protection Server, in which the server treats the issuer as the unprivileged user &quot;anonymous&quot;. It is useful only when authorization checking is disabled on the server machine (during the installation of a file server machine or when the <b>bos setauth</b> command has been used during other unusual circumstances). In normal circumstances, the Protection Server allows only privileged users to issue commands that change the Protection Database, and refuses to perform such an action even if the <b>-noauth</b> flag is provided.</dd> 
<dt><b>-encrypt</b></dt> 
<dd>Establishes an authenticated, encrypted connection to the Protection Server. It is useful when it is desired to obscure network traffic related to the transactions being done.</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using the server encryption key with the highest key version number in the local <i>/etc/openafs/server/KeyFile</i> file. The <b>pts</b> command interpreter presents the ticket, which never expires, to the BOS Server during mutual authentication. <p>Use this flag only when issuing a command on a server machine; client machines do not usually have a <i>/etc/openafs/server/KeyFile</i> file. The issuer of a command that includes this flag must be logged on to the server machine as the local superuser &quot;root&quot;. The flag is useful for commands invoked by an unattended application program, such as a process controlled by the UNIX <b>cron</b> utility. It is also useful if an administrator is unable to authenticate to AFS but is logged in as the local superuser &quot;root&quot;.</p> <p>Do not combine the <b>-cell</b> and <b>-localauth</b> options. A command on which the <b>-localauth</b> flag is included always runs in the local cell (as defined in the server machine's local <i>/etc/openafs/server/ThisCell</i> file), whereas a command on which the <b>-cell</b> argument is included runs in the specified foreign cell. Also, do not combine the <b>-localauth</b> and <b>-noauth</b> flags.</p> </dd> 
<dt><b>-auth</b></dt> 
<dd>Use the calling user's tokens from the kernel to communicate with the ptserver (that is, the same tokens displayed by <b>tokens</b>(1). This is the default if neither <b>-localauth</b> nor <b>-noauth</b> is given. <p>Since this option is the default, it is usually not useful for running single command line operations. However, it can be useful when running commands via <b>pts_interactive</b>(1), since otherwise it would be impossible to switch from, for example, <b>-localauth</b> back to using regular tokens during a bulk operation. See <b>pts_interactive</b>(1) for more details.</p> </dd>
</dl> <h2>PRIVILEGE REQUIRED</h2>
<p>Members of the system:administrators group can issue all <b>pts</b> commands on any entry in the Protection Database.</p>
<p>Users who do not belong to the system:administrators group can list information about their own entry and any group entries they own. The privacy flags set with the <b>pts setfields</b> command control access to entries owned by other users.</p> <h2>SEE ALSO</h2>
<p><b>pts_adduser</b>(1), <b>pts_apropos</b>(1), <b>pts_chown</b>(1), <b>pts_creategroup</b>(1), <b>pts_createuser</b>(1), <b>pts_delete</b>(1), <b>pts_examine</b>(1), <b>pts_help</b>(1), <b>pts_interactive</b>(1), <b>pts_listentries</b>(1), <b>pts_listmax</b>(1), <b>pts_listowned</b>(1), <b>pts_membership</b>(1), <b>pts_quit</b>(1), <b>pts_removeuser</b>(1), <b>pts_rename</b>(1), <b>pts_setfields</b>(1), <b>pts_setmax</b>(1), <b>pts_sleep</b>(1), <b>pts_source</b>(1)</p>
<p>The <i>OpenAFS Administration Guide</i> at &lt;http://docs.openafs.org/AdminGuide/&gt;.</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
