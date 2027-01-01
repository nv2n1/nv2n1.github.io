---

title: "abook(1)"
name: "abook"
section: "1"
letter: "a"
url: "/docs/linux/man/1-abook/"
description: "abook – text-based address book program"
---

<p>abook – text-based address book program</p> <h2>SYNOPSIS</h2>
<pre><code>abook [ OPTION ]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>abook</b> program. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</p>
<p><b>abook</b> is a text-based address book program. It contains Name, Email, Address and various Phone fields. It is designed for use with mutt, but can be equally useful on its own.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h --help</b></dt> 
<dd>Show usage.</dd> 
<dt><b>-C --config</b> <i>&lt;filename&gt;</i></dt> 
<dd>Use an alternative configuration file (default is <i>$HOME/.abook/abookrc</i>).</dd> 
<dt><b>--datafile</b> <i>&lt;filename&gt;</i></dt> 
<dd>Use an alternative addressbook file (default is <i>$HOME/.abook/addressbook</i>).</dd> 
<dt><b>--mutt-query</b> <i>&lt;string&gt;</i> [ <b>--outformat</b> <i>&lt;outputformat&gt;</i> ]</dt> 
<dd>Make a query for mutt (search the addressbook for <i>&lt;string&gt;</i>). <br/> The <b>--datafile</b> option, as documented above, may be used <b>BEFORE</b> this option to search a different addressbook file. <br/> Only a subset of the below <i>&lt;outputformat&gt;</i> are allowed: <b>mutt</b> (default), <b>vcard</b> and <b>custom</b></dd> 
<dt><b>--convert</b> [ <b>--informat</b> <i>&lt;inputformat&gt;</i> ] [ <b>--infile</b> <i>&lt;inputfile&gt;</i> ] [ <b>--outformat</b> <i>&lt;outputformat&gt;</i> ] [ <b>--outfile</b> <i>&lt;outputfile&gt;</i> ]</dt> 
<dd>Converts <i>&lt;inputfile&gt;</i> in <i>&lt;inputformat&gt;</i> to <i>&lt;outputfile&gt;</i> in <i>&lt;outputformat&gt;</i> (defaults are <b>abook</b>, <b>stdin</b>, <b>text</b> and <b>stdout</b>). <p>The following <i>inputformats</i> are supported: <br/> - <b>abook</b> abook native format <br/> - <b>ldif</b> ldif / Netscape addressbook <br/> - <b>mutt</b> mutt alias <br/> - <b>pine</b> pine addressbook <br/> - <b>csv</b> comma separated values <br/> - <b>palmcsv</b> Palm comma separated values <br/> - <b>vcard</b> VCard addressbook</p> <p>The following <i>outputformats</i> are supported: <br/> - <b>abook</b> abook native format <br/> - <b>ldif</b> ldif / Netscape addressbook (.4ld) <br/> - <b>mutt</b> mutt alias <br/> - <b>html</b> html document <br/> - <b>pine</b> pine addressbook <br/> - <b>vcard</b> VCard addressbook <br/> - <b>csv</b> comma separated values <br/> - <b>palmcsv</b> Palm comma separated values <br/> - <b>elm</b> elm alias <br/> - <b>text</b> plain text <br/> - <b>spruce</b> Spruce address book <br/> - <b>wl</b> Wanderlust address book <br/> - <b>bsdcal</b> BSD calendar <br/> - <b>custom</b> Custom output format, see below</p> </dd> 
<dt><b>--outformatstr</b> <i>&lt;string&gt;</i></dt> 
<dd>Only used if <b>--mutt-query</b> <i>or</i> <b>--convert</b> is specified <i>and</i> <b>--outformat</b>=<i>custom</i>. <i>&lt;string&gt;</i> is a format string allowing placeholders. <br/> A placeholder can be any of the standard fields names (see <b><a href="/docs/linux/man/5-abookrc/">abookrc</a></b>(5)) and must be encapsulated by curly brackets. <br/> The default value is &quot;{nick} ({name}): {mobile}&quot; <br/> If <i>&lt;string&gt;</i> starts with <i>!</i> only entries whose all fields from <i>&lt;string&gt;</i> are non-NULL are included.</dd> 
<dt><b>--add-email</b></dt> 
<dd>Read an e-mail message from stdin and add the sender to the addressbook.</dd> 
<dt><b>--add-email-quiet</b></dt> 
<dd>Same as --add-email but doesn't confirm adding.</dd> 
<dt><b>--formats</b></dt> 
<dd>List available formats.  </dd>
</dl> <h2>COMMANDS DURING USE</h2>
<p>Press '<b>?</b>' during use to get a list of commands.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mutt/">mutt</a></b>(1), <b><a href="/docs/linux/man/5-abookrc/">abookrc</a></b>(5)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Alan Ford &lt;alan@whirlnet.co.uk&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
<p><b>abook</b> was written by Jaakko Heinonen &lt;jheinonen@users.sourceforge.net&gt;</p>
