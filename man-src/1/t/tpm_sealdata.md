---

title: "tpm_sealdata(1)"
name: "tpm_sealdata"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tpm_sealdata/"
description: "tpm_sealdata – seal input data to the system's TPM"
---

<p><br/>
TPM Management - tpm_sealdata
</p><h2>NAME</h2>
<p>tpm_sealdata - seal input data to the system's TPM</p> <h2>SYNOPSIS</h2>
<pre><code>tpm_sealdata [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm_sealdata</b> seals sensitive input data to the SRK of the system's TPM and optionally a PCR configuration. Backup your data, it is unrecoverable from this format if the SRK changes or the specified PCR configuration is unreproducable. The result can be unsealed by functions in libtpm_unseal, such as <b><a href="/docs/linux/man/3-tpmunsealfile/">tpmUnsealFile</a></b>(3).</p>

<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display command usage info.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display command version info.</dd> 
<dt><b>-l</b>, <b>--log</b> [none|error|info|debug]</dt> 
<dd>Set logging level.</dd> 
<dt><b>-i</b>, <b>--infile FILE</b></dt> 
<dd>File containing input data to seal.</dd> 
<dt><b>-o</b>, <b>--outfile FILE</b></dt> 
<dd>Output file. Default is STDOUT.</dd> 
<dt><b>-p</b>, <b>--pcr NUMBER</b></dt> 
<dd>Seal data to the current value of the specified pcr. This option can be given NUM_PCRS times. The specified pcr is in the range of 0 to NUM_PCRS-1. NUM_PCRS is at least 16 but may vary by platform.</dd> 
<dt><b>-z</b>, <b>--well-known</b></dt> 
<dd>Use TSS_WELL_KNOWN_SECRET (20 zero bytes) as the SRK password. You will not be prompted for the SRK password with this option.</dd> 
<dt><b>-u</b>, <b>--unicode</b></dt> 
<dd>Use TSS UNICODE encoding for the SRK password to comply with applications using TSS popup boxes.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tpm_takeownership/">tpm_takeownership</a></b>(8), <b><a href="/docs/linux/man/3-tpmunsealfile/">tpmUnsealFile</a></b>(3)</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;trousers-users@lists.sourceforge.net&gt;</p>
