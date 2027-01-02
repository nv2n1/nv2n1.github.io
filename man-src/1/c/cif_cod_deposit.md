---
title: "cif_cod_deposit(1)"
name: "cif_cod_deposit"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_cod_deposit/"
description: "cif_cod_deposit – deposit CIFs into COD database using CGI deposition interface."
---

<p>cif_cod_deposit – deposit CIFs into COD database using CGI deposition interface.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_cod_deposit --options structure1.cif structure*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Deposit CIFs into COD database using CGI deposition interface.</p>
 <h2>OPTIONS</h2>
<p>-c, --config config-file-with-password.cfg <br/> Specify which file holds depositor user name and <br/> password. Default: &quot;~/.cod_deposit.cfg&quot;.</p>

<p>-h, --host test.crystallography.net <br/> Specify the host to which the structure should be <br/> deposited to.</p>

<p>-p, --path cgi-bin/cif-deposit.pl <br/> Specify script path within the host to use for structure <br/> upload.</p>

<p>-u, --url http://test.crystallography.net/cgi-bin/cif-deposit.pl <br/> Specify the full URL to use for structure uploading. <br/> Default: combine --host and --path values using <br/> the &quot;http://&quot; protocol and &quot;/&quot;.</p>

<p>-d, --deposition-type published <br/> Specify the deposition type under which the structure <br/> should be deposited. Accepted values: <br/> [&quot;published&quot;, &quot;personal&quot;, &quot;prepublication&quot;]. <br/> Default: &quot;published&quot;.</p>

<p>-s, --separate-outputs folder-to-put-deposition-outputs/ <br/> Specify a folder to put deposition output for each <br/> deposited file.</p>

<p>-r, --read-stdin <br/> Read a list of CIF and Fobs file names from the standard <br/> input in format <br/> &lt;CIF file&gt; [&lt;Fobs file&gt;]* <br/> for example: <br/> Ice.cif <br/> bi5014sup1.cif all.hkl <br/> bi5005sup1.cif bi50051sup2.hkl bi50052sup3.hkl</p>

<p>--cif &quot;input1.cif input*.cif&quot; <br/> Specify a list of CIF files to be deposited.</p>
<p>--add-cif &quot;input1.cif input*.cif&quot; <br/> Specify additional CIF files to be deposited.</p>
<p>--clear-cif <br/> Clear the list of CIF files to be deposited.</p>

<p>--hkl, --fobs <br/> Specify a list of Fobs files to be deposited.</p>
<p>--add-hkl, --add-fobs <br/> Specify additional Fobs files to be deposited.</p>
<p>--clear-hkl, --clear-fobs <br/> Clear the list of Fobs files to be deposited.</p>

<p>--replace <br/> Specify that the given files are replacements for <br/> previously deposited data.</p>

<p>--release-data <br/> Specify that given files were previously deposited as <br/> prepublication material and should be now released into <br/> the public domain.</p>

<p>--log-message, --log-msg <br/> Specify the log message for redeposited structures.</p>

<p>--script <br/> Do not deposit, print the commands to be executed <br/> on deposition instead.</p>
<p>--run <br/> Enable the execution of deposition commands instead <br/> of simply printing them. Default.</p>

<p>--strict,</p>
<p>--no-ignore-unpaired-datablocks, --dont-ignore-unpaired-datablocks <br/> Stop the deposition if any CIF data block cannot be <br/> paired to any Fobs data blocks (provided that any <br/> unpaired data blocks exist). Default.</p>
<p>--silent, --ignore-unpaired-datablocks <br/> Ignore unpaired CIF and Fobs data blocks.</p>

<p>--require-only-doi <br/> Do not require any other bibliographic information to be <br/> present if CIF data block contains resolvable DOI.</p>
<p>--require-full-bibliography <br/> Require all bibliographic information to be present in <br/> submitted CIF file. Default.</p>

<p>--use-wipe <br/> Use the 'wipe' command to remove temporary password <br/> files. Revert to using 'rm' if 'wipe' is not available. <br/> Default.</p>
<p>--no-use-wipe, --dont-use-wipe, --use-rm <br/> Use the 'rm' command to remove temporary password files.</p>

<p>--common-cif-header <br/> Use the standard COD CIF header. Default.</p>
<p>--iucr-cif-header <br/> Use the COD CIF header agreed with IUCr.</p>
<p>--amcsd-cif-header <br/> Use the COD CIF header agreed with R.D.</p>
<p>--crystaleye-cif-header <br/> Use the COD CIF header agreed with P.M.-R.</p>

<p>--print-timestamps <br/> Print timestamps to STDOUT at the start and end of <br/> each CIF file deposition. Default.</p>
<p>--no-print-timestamps, --dont-print-timestamps <br/> Do not print timestamps to STDOUT at the start and end <br/> of each CIF file deposition.</p>

<p>-P, --progress <br/> Ask cif-deposit.pl to report progress of the deposition.</p>
<p>-P-, --no-progress <br/> Silence cif-deposit.pl deposition progress report messages. <br/> Default.</p>

<p>--output-mode html <br/> Specify the output mode. Accepted values: <br/> [&quot;html&quot;, &quot;stdout&quot;]. Default: &quot;html&quot;.</p>

<p>-D, --debug <br/> Request output of the progress information from <br/> cif-deposit.pl to the HTTP server log.</p>
<p>-D-, --no-debug <br/> Disable the output of the progress information from <br/> cif-deposit.pl to the HTTP server log. Default.</p>

<p>--help, --usage <br/> Output a short help message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_cod_deposit bugs using e-mail: cod-bugs@ibt.lt</p>
