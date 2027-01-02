---
title: "cil(1)"
name: "cil"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cil/"
description: "cil – the command-line issue list"
---

<p>cil – the command-line issue list</p> <h2>SYNOPSIS</h2>
<pre><code>    $ cil init
    $ cil summary
    $ cil list
    $ cil list --status=New
    $ cil list --label=Release-v0.1
    $ cil list --is-open
    $ cil add
    ... added issue 'cafebabe' ...
    $ cil show cafebabe
    $ cil edit cafebabe
    $ cil status cafebabe InProgress
    $ cil comment cafebabe
    ... added comment 'deadbeef' ...
    $ cil attach cafebabe filename.txt
    ... added attachment 'decaf7ea' ...
    $ cil extract decaf7ea
    $ cil extract decaf7ea --filename=other_filename.txt
    $ cil am email.txt
    $ cil track
    $ cil fsck</code></pre><h2>DESCRIPTION</h2>
<p>Cil is a small but useful command-line issue list. It saves issues, comments and attachments as local files which you can check in to your repository.</p>
<dl> 
<dt>init [--path=PATH] [--bare]</dt> 
<dd>Creates a local '.cil' file and an 'issues' directory. If PATH is specified, the config file and directory will be created in the destination directory. <p>Usually, cil will write a small &quot;.cil&quot; file such that you can use various filter commands immediately and can also serve as an example config file. Using &quot;--bare&quot; just touches the &quot;.cil&quot; config file ready for your own manipulation.</p> </dd> 
<dt>summary [filters]</dt> 
<dd>Displays a one line summary for each issue. You may filter on both the Status and Label fields.</dd> 
<dt>list [filters]</dt> 
<dd>Shows each issue with more information. You may filter on both the Status and Label fields.</dd> 
<dt>add [--mine] [summary]</dt> 
<dd>Adds an issues after you have edited the input. Text passed after 'add' will be used as the bug summary line. <p>If you use the --mine flag, the AssignedTo field is automatically set to you (saves having to copy and paste the CreatedBy field).</p> </dd> 
<dt>show ISSUE</dt> 
<dd>Shows the issue name with more detail.</dd> 
<dt>status ISSUE NEW_STATUS</dt> 
<dd>Shortcut so that you can set a new status on an issue without having to edit it.</dd> 
<dt>depends-on ISSUE1 ISSUE2</dt> 
<dd>Shortcut so that cil will add a 'DependsOn' from issue 1 to issue 2. Conversley, issue 2 will also then contain a 'Precedes' pointer to issue 1.</dd> 
<dt>precedes ISSUE1 ISSUE2</dt> 
<dd>This is the exact opposite of &quot;depends-on&quot; and is here for convenience and completeness. ie. issue 1 has to be completed before issue 2.</dd> 
<dt>status ISSUE NEW_STATUS</dt> 
<dd>Shortcut so that you can set a new status on an issue without having to edit it.</dd> 
<dt>steal ISSUE</dt> 
<dd>Shortcut to assign this issue to yourself. It reads your &quot;~/.cilrc&quot; file for your UserName and UserEmail and uses this to populate the &quot;AssignedTo&quot; field in the issue.</dd> 
<dt>edit ISSUE</dt> 
<dd>Edits the issue. If it changes, set the updates time to now.</dd> 
<dt>comment ISSUE</dt> 
<dd>Adds a comment to an issues after you have edited the input.</dd> 
<dt>attach ISSUE FILENAME</dt> 
<dd>Adds that particular filename to an existing issue.</dd> 
<dt>extract ATTACHMENT [--filename=FILENAME]</dt> 
<dd>Extracts the file from the attachment number. If filename if given uses that, otherwise it will use the original one saved along with the attachment.</dd> 
<dt>am</dt> 
<dd>Applies an email message to the issue list. It tries to figure out the type of email it is, whether it is a new issue or a comment on an already existing issue. For example, if it can find valid issue names in the subject or body of the message, it adds it as a comment to that issue. If it can't find any valid issue names, it presumes it's a new issue and adds that. <p>Note: this command will deal with Mailbox format files later on.</p> </dd> 
<dt>track ISSUE</dt> 
<dd>This command outputs one or more command which you should run so that your VCS knows about your issue. It makes sure all the comments and attachments are done too.</dd> 
<dt>fsck</dt> 
<dd>Tries to help you organise your issues if any aren't valid or have broken relationships.</dd>
</dl> <h2>FILTERS</h2>
<p>Filters can be used on both the &quot;summary&quot; and &quot;list&quot; commands. Most can be combined. See each individual filter for details.</p>
<dl> 
<dt>--status=STATUS</dt> 
<dd>You can choose any of the Statuses which might appear in your issues. This status does not have to be defined in your &quot;.cil&quot; file, even if you have &quot;StatusStrict&quot; turned on.</dd> 
<dt>--label=LABEL</dt> 
<dd>You can choose any of the Labels which might appear in your issues. This label does not have to be defined in your &quot;.cil&quot; file, even if you have &quot;LabelStrict&quot; turned on.</dd> 
<dt>--is-open, --is-closed</dt> 
<dd>These check both &quot;StatusOpenList&quot; and &quot;StatusClosedList&quot; from your &quot;.cil&quot; file. If both are specified, you're likely to get no issues unless you explicitly defined a status as being in both lists (for whatever reason you have).</dd> 
<dt>--assigned-to=EMAIL_ADDRESS, --is-mine</dt> 
<dd>These items are mutually exclusive. The &quot;--assigned-to&quot; just checks the email address in the AssignedTo field. It does not match anything else in that field, including any preceding name or any angle brackets. <p>The &quot;--is-mine&quot; filter is a shortcut to asking if AssignedTo is you. Cil knows your email address if you define it in your user's &quot;~/.cilrc&quot; file as &quot;UserEmail&quot;.</p> </dd>
</dl> <h2>.cil</h2>
<p>The &quot;.cil&quot; file is used to configure bits and pieces within cil for this particular issue list. The following options are available and where stated, may be declared multiple times:</p>
<p>The &quot;.cil&quot; file is fairly simple and an example can be seen here:</p>

<pre>    UseGit: 1
    StatusStrict: 1
    StatusOpenList: New
    StatusOpenList: InProgress
    StatusClosedList: Finished
    LabelStrict: 1
    LabelAllowedList: Type-Enhancement
    LabelAllowedList: Type-Defect
    LabelAllowedList: Priority-High
    LabelAllowedList: Priority-Medium
    LabelAllowedList: Priority-Low
</pre>
<dl> 
<dt>UseGit</dt> 
<dd>Default: 0, Type: Boolean (0/1) <p>Determines whether to use Git or not. Some features require Git though Cil is perfectly usable without.</p> </dd> 
<dt>StatusStrict</dt> 
<dd>Default: 0, Type: Boolean (0/1) <p>If this is set to a true value then cil checks that the status you enter into an issue (after adding or editing) is also in the allowed list (see StatusAllowedList).</p> </dd> 
<dt>StatusOpenList</dt> 
<dd>Default: empty, Type: List <p>This list is checked against when filtering with --is-open.</p> </dd> 
<dt>StatusClosedList</dt> 
<dd>Default: empty, Type: List <p>This list is checked against when filtering with --is-closed.</p> </dd> 
<dt>StatusAllowedList</dt> 
<dd>This list is automatically generated from the StatusOpenList and the StatusClosedList. It does not have to appear in the config file.</dd> 
<dt>LabelStrict</dt> 
<dd>Default: 0, Type: Boolean (0/1) <p>This determines that labels you enter are checked against LabelAllowedList. Set to 1 if you require this feature.</p> </dd> 
<dt>LabelAllowedList</dt> 
<dd>Default: empty, Type: List <p>This determines which labels are allowed if you have turned on LabelStrict.</p> </dd>
</dl> <h2>~/.cilrc</h2>
<p>The &quot;~/.cilrc&quot; file is read to configure the user's preferences for all cil lists they're using. It is of the same format as the &quot;.cil&quot; file and contains the following options:</p>

<pre>    UserName: Andrew Chilton
    UserEmail: andychilton@gmail.com
</pre>
<dl> 
<dt>UserName</dt> 
<dd>Default: 'Name', Type: String <p>This is used as a default in the &quot;CreatedBy&quot; and &quot;AssignedTo&quot; fields in any issues/comments/attachments you add.</p> </dd> 
<dt>UserEmail</dt> 
<dd>Default: 'Email', Type: String <p>This is used as a default in the &quot;CreatedBy&quot; and &quot;AssignedTo&quot; fields in any issues/comments/attachments you add.</p> </dd>
</dl> <h2>BUGS</h2>
<p>Probably. Let me know :-)</p> <h2>TODO</h2>
<p>To get a ToDo list for cil, clone the repo, find the issues/ dir and type:</p>

<pre>    $ cil --is-open
</pre>
<p>This gives the current outstanding issues in cil.</p> <h2>AUTHOR</h2>
<p>Andrew Chilton &lt;andychilton@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008 by Andrew Chilton</p>
<p>Cil is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt; or write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.</p>
