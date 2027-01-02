---
title: "khard(1)"
name: "khard"
section: "1"
letter: "k"
url: "/docs/linux/man/1-khard/"
description: "khard – Console address book manager"
---

<p>khard – Console address book manager</p> <h2>SYNOPSIS</h2>
<pre><code>usage: khard [-h] [-c CONFIG] [--debug] [--skip-unparsable] [-v]
             SUBCOMMAND ...</code></pre><h3>Positional Arguments</h3><dl> 
<dt><b>SUBCOMMAND</b></dt> 
<dd>Possible choices: list, ls, show, details, template, birthdays, bdays, email, phone, postaddress, post, postaddr, new, add, add-email, merge, edit, modify, ed, copy, cp, move, mv, remove, delete, del, rm, addressbooks, abooks, filename, file</dd>
</dl><h3>Named Arguments</h3><dl> 
<dt><b>-c, --config</b></dt> 
<dd>config file to use <p>The default value and the syntax of the config file are explained in <b>khard.conf(5)</b>.</p> </dd> 
<dt><b>--debug</b></dt> 
<dd>enable debug output</dd> 
<dt><b>--skip-unparsable</b></dt> 
<dd>skip unparsable vcard files</dd> 
<dt><b>-v, --version</b></dt> 
<dd>show program’s version number and exit</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>khard</b> is an address book for the Unix command line. It can read, create, modify and delete vCard address book entries. <b>khard</b> only works with a local store of vCard files. It is intended to be used in conjunction with other programs like an email client, text editor, vdir synchronizer or VOIP client.</p> <h2>SUBCOMMANDS</h2>
<p>The functionality of khard is divided into several subcommands. All of these have their own help text which can be seen with <b>khard SUBCOMMAND --help</b>. The full list of subcommands and all options can be found in <b>khard-subcommands(1)</b>.</p>
<p>Many subcommands accept search terms to limit the number of contacts they should work on, display or present for selection. The syntax is described in Search query syntax.</p> <h3>Listing subcommands</h3>
<p>These subcommands list information of several contacts who match a search query.</p> <dl> 
<dt><b>list</b></dt> 
<dd>list all (selected) contacts</dd> 
<dt><b>birthdays</b></dt> 
<dd>list birthdays (sorted by month and day)</dd> 
<dt><b>email</b></dt> 
<dd>list email addresses</dd> 
<dt><b>phone</b></dt> 
<dd>list phone numbers</dd> 
<dt><b>postaddress</b></dt> 
<dd>list postal addresses</dd> 
<dt><b>filename</b></dt> 
<dd>list filenames of all matching contacts</dd>
</dl><h3>Detailed display</h3>
<p>These subcommands display detailed information about one contact.</p> <dl> 
<dt><b>show</b></dt> 
<dd>display detailed information about one contact, supported output formats are “pretty”, “yaml” and “vcard”</dd>
</dl><h3>Modifying subcommands</h3>
<p>These subcommands are used to modify contacts.</p> <dl> 
<dt><b>edit</b></dt> 
<dd>edit the data of a contact, supported formats for editing are “yaml” and “vcard”</dd> 
<dt><b>new</b></dt> 
<dd>create a new contact</dd> 
<dt><b>add-email</b></dt> 
<dd>Extract email address from the “From:” field of an email header and add to an existing contact or create a new one</dd> 
<dt><b>merge</b></dt> 
<dd>merge two contacts</dd> 
<dt><b>copy</b></dt> 
<dd>copy a contact to a different addressbook</dd> 
<dt><b>move</b></dt> 
<dd>move a contact to a different addressbook</dd> 
<dt><b>remove</b></dt> 
<dd>remove a contact</dd>
</dl><h3>Other subcommands</h3> <dl> 
<dt><b>addressbooks</b></dt> 
<dd>list all address books</dd> 
<dt><b>template</b></dt> 
<dd>print an empty yaml template</dd>
</dl><h2>SEARCH QUERY SYNTAX</h2>
<p>Search queries consist of one or more command line arguments. Each can be a simple search term or a search term for a specific field. The field name is separated from the search term by a colon (<b>:</b>) without any spaces.</p>
<p>Spaces in the field name have to be replaced with underscores.</p>
<p>The available fields are the same fields as in the YAML template with the exception of the five name components (first, last, prefix, suffix, additional). But there is the special pseudo field specifier <b>name:</b> which will search in <i>any</i> name related field (including nicknames and formatted names).</p>
<p>If a field name is not known the search term is interpreted as a plain search term and the string (including the colon) is looked up in any field of the contact.</p> <h2>CONFIGURATION</h2>
<p>See <b>khard.conf(5)</b>.</p> <h2>Copyright</h2>
<p>2020, Eric Scheibler</p>
