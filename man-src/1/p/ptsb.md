---
title: "ptsb(1)"
name: "ptsb"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ptsb/"
description: "ptsb – Interact with you Permanent TSB homebanking from your shell!"
---

<p>ptsb – Interact with you Permanent TSB homebanking from your shell!</p> <h2>SYNOPSIS</h2>
<p>ptsb [options]</p><h3>Print accounts balance:</h3><dl> 
<dt>&quot;ptsb [ -F <i>/path/of/conf/file</i> ] -b&quot;</dt> 

</dl><h3>Print account statement:</h3><dl> 
<dt>&quot;ptsb [ -F <i>/path/of/conf/file</i> ] -s -a c -n &lt;4digits&quot; -f yyyy/mm/dd -t yyyy/mm/dd&gt;</dt> 

</dl><p>If your are running Linux you can use the date --date command to simplify the date range definition. You can put these aliases on your ~/.bashrc:</p><pre><code>    alias ptsb_stat='ptsb --statement -a c -n xyzt'
    alias ptst_last_month="statement_current -f `date +%Y/%m/%d --date='1 month ago'` -t `date +%Y/%m/%d`"</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-h | --help</b></dt> 
<dd>this help usage message!</dd> 
<dt><b>-D | --debug</b></dt> 
<dd>Enable debug. This will be more verbose and will leave html on the current working directory.</dd> 
<dt><b>-F </b><b><i>/path/to/config/file</i></b><b> | --file </b><b><i>/path/to/config/file</i></b><b></b></dt> 
<dd>filename configuration file path (default: <i>~/.ptsbrc</i>). Please refer to manual page to see how this file is built.</dd> 
<dt><b>-b | --balance</b></dt> 
<dd>print account balance</dd> 
<dt><b>-s | --statement</b></dt> 
<dd>print account statement</dd> 
<dt><b>-T type | --transation-type type</b></dt> 
<dd>Type of transaction to look on the statement. Type can be: ALL, WITHDRAWAL, DEPOSIT</dd> 
<dt><b>-f | --from--date yyyy/mm/dd</b></dt> 
<dd>from date</dd> 
<dt><b>-t | --to-date yyyy/mm/dd</b></dt> 
<dd>to date</dd> 
<dt><b>-a [c | v] | --account-type [c | v]</b></dt> 
<dd>account type: can be 'c' (current account) or 'v' for (visa card)</dd> 
<dt><b>-n digits | --account-num digits</b></dt> 
<dd>4 digits representing the last 4 digits of the account number or visa card number.</dd> 
<dt><b>-N | --no-balance</b></dt> 
<dd>Do not print balance when printing statement.</dd> 
<dt><b>-r | --regexp</b></dt> 
<dd>When printing statement grep using the regexp provided</dd> 
<dt><b>-e | --expr</b></dt> 
<dd>where expression is a mathematical expression like  <pre>    '&lt;300'
    '=300'
    '&gt;=300'
    </pre> <p>the expression will test the euro amount column only lines matching the expression will be printed</p> </dd> 
<dt><b>-g | --graph</b></dt> 
<dd>Print graph of the statement using gnuplot. Gnuplot is required!</dd> 
<dt><b>-i </b><b><i>path</i></b><b> | --image </b><b><i>path</i></b><b></b></dt> 
<dd>Save PNG image in path.</dd> 
<dt><b>-o </b><b><i>filename</i></b><b> | --output </b><b><i>filename</i></b><b></b></dt> 
<dd>Save the output of the statement inside a CSV file named <i>filename</i>. CSV format is: <p>date,description,amount,balance</p> <p>last field presence depends on the -N flag.</p> </dd> 
<dt><b>-v | --version</b></dt> 
<dd>Print version</dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>Configuration file default location is <i>~/.ptsbrc</i> and it looks like this:</p>

<pre>    -------8&lt; -- ~/.ptsbrc --&gt;8----------
    open24_number=your_open24_number
    password=your_internet_password
    pan=your_personal_access_number
    -------8&lt; ---------------&gt;8----------
</pre>
<p>However you can put wherever you want. Just remember to use then the option -F <i>/path/to/your/location</i>.</p>
<p>Lines beginning with # will be interpreted as comment.</p>
<p>Starting from release 0.08 ptsb will use GnuPG to encrypt the configuration file using the private key of the user. Therefore you'll have to create your key if you didn't do this yet.</p>
<p>In case you want to decrypt your ptsbrc file use this command:</p>

<pre>    $ gpg -d /path/to/your/ptsbrc
</pre>
<p>This will print the encrypted file on the standard output.</p> <h2>SEE ALSO</h2>
<ul> <li><b>Official CPAN page for Finance::Bank::IE::PermanentTSB</b> <p>&lt;http://search.cpan.org/~pallotron/Finance-Bank-IE-PermanentTSB/lib/Finance/Bank/IE/PermanentTSB.pm&gt;</p> </li> <li><b>Author homepage</b> <p>&lt;http://www.pallotron.net&gt;</p> </li> <li><b>Author Blog (italian)</b> <p>&lt;http://www.vitadiunsysadmin.net&gt;</p> </li> <li><b>Author homepage on CPAN</b> <p>&lt;http://search.cpan.org/~pallotron/&gt;</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Angelo &quot;pallotron&quot; Failla - &lt;pallotron@freaknet.org&gt;</p> <h2>BUGS</h2>
<p>Please report bugs to the author, no bug tracking system is set up yet.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009 by Angelo &quot;pallotron&quot; Failla</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
