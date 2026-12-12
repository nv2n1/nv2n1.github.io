---

title: "kabcclient(1)"
name: "kabcclient"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kabcclient/"
description: "kabcclient – commandline client for the KDE addressbook"
---

<p> kabcclient &#8211; commandline client for the KDE addressbook </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>kabcclient</code> [[-A] | [-R] | [-M] | [-S] | [-L]] [&#8211;match-case] [&#8211;nosave] [-ic&nbsp;<i>codec</i>] [-if&nbsp;<i>format</i>] [-if-opts&nbsp;<i>format-options</i>] [-oc&nbsp;<i>codec</i>] [-of&nbsp;<i>format</i>] [-of-opts&nbsp;<i>format-options</i>] [input-data]</dt></dl>
<h2>DESCRIPTION</h2>
<p> <code>kabcclient</code></p>
<dd>allows commandline access to the KDE addressbook, for example in shell scripts. It supports input from stdin or through additional commandline arguments. Output is always written to stdout.</dd>
<h2>OPTIONS</h2>
<p> <i>Operation modes</i></p>
<dl>
<dd>
<p> <code>-A, --add</code></p>
</dd><dl>
<dd> Add a new contact entry to the addressbook</dd></dl>
<p> <code>-R, --remove</code></p>
<dl>
<dd> Removes an existing contact entry from the addressbook</dd></dl>
<p> <code>-M, --merge</code></p>
<dl>
<dd> Merges input data with an existing contact entry from the addressbook. This appends any new information to the already existing one</dd></dl>
<p> <code>-S, --search</code></p>
<dl>
<dd> Searches the addressbook for matching contact entries</dd></dl>
<p> <code>-L, --list</code></p>
<dl>
<dd> Lists all contact entries of the addressbook</dd></dl>
</dl>
<p> <i>Input options</i></p>
<dl>
<dd>
<p> <code>-ic, --input-codec</code></p>
</dd><dl>
<dd> Pass input text through a specified text encoding. See <code>-ic</code><i> help</i> for additional information about input codecs. Default is <i>local</i> which will use the codec for the current <code><a href="/docs/linux/man/5-locale/">locale</a></code>(5) settings</dd></dl>
<p> <code>-if, --input-format</code></p>
<dl>
<dd> Parses the input text according to given formatting rules. See <code>-if</code><i> help</i> for available formats. Default is <i>search</i></dd></dl>
<p> Instead of reading input text kabcclient can show a dialog for selecting contacts using the input format</p>
<dl>
<dd> <i>dialog</i></dd></dl>
<p> <code>-if-opts, --input-format-options</code></p>
<dl>
<dd> Additional options for the chosen input format. Can be optional as well as mandatory depending on the format. See <code>-if-opts</code><i> help</i> for available format options</dd></dl>
</dl>
<p> <i>Output options</i></p>
<dl>
<dd>
<p> <code>-oc, --output-codec</code></p>
</dd><dl>
<dd> Pass output text through a specified text encoding. See <code>-oc</code><i> help</i> for additional information about output codecs. Default is <i>local</i> which will use the codec for the current <code><a href="/docs/linux/man/5-locale/">locale</a></code>(5) settings.</dd></dl>
<p> <code>-of, --output-format</code></p>
<dl>
<dd> Formats the output text according to given formatting rules. See <code>-of</code><i> help</i> for available formats. Default is <i>vcard</i></dd></dl>
<p> <code>-of-opts, --output-format-options</code></p>
<dl>
<dd> Additional options for the chosen output format. Can be optional as well as mandatory depending on the format. See <code>-of-opts</code><i> help</i> for available format options</dd></dl>
</dl>
<p> <i>Additional options</i></p>
<dl>
<dd>
<p> <code>--match-case</code></p>
</dd><dl>
<dd> Use case sensitive text matching when comparing input text with contact entries</dd></dl>
<p> <code>--nosave</code></p>
<dl>
<dd> Perform information changing operations like <code>-A, -R</code> or <code>-M</code> only in memory but do not write the changes back to the addressbook</dd></dl>
</dl>
<h2>DIAGNOSTICS</h2>
<p> As usual an exit status of zero indicates success. Depending on the chosen operation mode a non-zero exit status indicates a certain problem the application encountered </p>
<p> <i>ADD</i></p>
<dl>
<dd>
<p> 1</p>
</dd><dl>
<dd> Reading the input text failed</dd></dl>
<p> 2</p>
<dl>
<dd> Creating a suitable contact entry from the input text failed, e.g. not data or wrongly formatted input for the chosen input format</dd></dl>
<p> 3</p>
<dl>
<dd> Saving the addressbook changes failed. This can be caused for example by other applications currently locking the addressbook.</dd></dl>
</dl>
<p> <i>REMOVE</i></p>
<dl>
<dd>
<p> 1</p>
</dd><dl>
<dd> Reading the input text failed</dd></dl>
<p> 2</p>
<dl>
<dd> The program could not remove any contact entry from the addressbook. This can be caused by failing to parse the input text, failing to find a matching contact entry in the addressbook or finding more than one matching contact entry in the addressbook. In the latter case an error message is written to stderr</dd></dl>
<p> 3</p>
<dl>
<dd> Saving the addressbook changes failed. This can be caused for example by other applications currently locking the addressbook.</dd></dl>
</dl>
<p> <i>MERGE</i></p>
<dl>
<dd>
<p> 1</p>
</dd><dl>
<dd> Reading the input text failed</dd></dl>
<p> 2</p>
<dl>
<dd> The program could not merge the input with any contact entry from the addressbook. This can be caused by failing to parse the input text, failing to find a matching contact entry in the addressbook or finding more than one matching contact entry in the addressbook. In the latter case an error message is written to stderr</dd></dl>
<p> 3</p>
<dl>
<dd> Saving the addressbook changes failed. This can be caused for example by other applications currently locking the addressbook.</dd></dl>
<p> <i>SEARCH</i>, 1</p>
<dl>
<dd> Reading the input text failed</dd></dl>
<p> 2</p>
<dl>
<dd> The program could not find any matching contact entry in the addressbook. This can be caused by failing to parse the input text or failing to find a matching contact entry in the addressbook</dd></dl>
</dl>
<h2>EXAMPLES</h2>
<p> <i>Look for contact entries with Joe in either name or email addresses</i> </p>
<dl>
<dd>
<pre>
kabcclient -S Joe
</pre>
</dd></dl>
<p> <i>Do the same but use case sensitive matching</i> </p>
<dl>
<dd>
<pre>
kabcclient --match-case -S Joe
</pre>
</dd></dl>
<p> <i>Do the same but read input text from stdin</i> </p>
<dl>
<dd>
<pre>
echo &quot;Joe&quot; | kabcclient --match-case -S
</pre>
</dd></dl>
<p> <i>Try to add a new contact entry using data from a formatted email address</i> </p>
<dl>
<dd>
<pre><code>
kabcclient-- nosave-- add - if email "Marilyn Monroe &lt;mmonroe [at] moviestars.com&gt;"
</code></pre>
</dd></dl>
<p> <i>Do the same but this time really save the changed addressbook</i> </p>
<dl>
<dd>
<pre><code>
kabcclient-- add - if email "Marilyn Monroe &lt;mmonroe [at] moviestars.com&gt;"
</code></pre>
</dd></dl>
<p> <i>Listing the available input formats</i> </p>
<dl>
<dd>
<pre>
kabcclient -if help
</pre>
</dd></dl>
<p> <i>Listing the available output formats</i> </p>
<dl>
<dd>
<pre>
kabcclient -of help
</pre>
</dd></dl>
<p> <i>Listing the available options for the &#8217;email&#8217; output format</i> </p>
<dl>
<dd>
<pre>
kabcclient -of email -of-opts help
</pre>
</dd></dl>
<p> <i>Listing all email addresses for all contacts containing &#8216;Marilyn&#8217;</i> </p>
<dl>
<dd>
<pre>
kabcclient -of email -of-opts allemails -S Marilyn
</pre>
</dd></dl>
<p> <i>Remove all contacts the user selected in the contact selection dialog</i> </p>
<dl>
<dd>
<pre>
kabcclient --remove -if dialog
</pre>
</dd></dl>
<p> <i>Export selected contacts to a VCard (default output format) file</i> </p>
<dl>
<dd>
<pre>
kabcclient -S -if dialog &gt; contacts.vcf
</pre>
</dd></dl>
<h2>AUTHOR</h2>
<p> This manual page was written by Kevin Krammer &lt;kevin.krammer [at] gmx.at&gt;. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation. </p>
<p> On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
<h2>AUTHOR</h2>
<p> <code>Kevin Krammer</code> &lt;kevin.krammer [at] gmx.at&gt;</p>
<dl>
<dd> Author</dd></dl>
