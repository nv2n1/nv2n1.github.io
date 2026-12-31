---

title: "nfanon(1)"
name: "nfanon"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfanon/"
description: "nfanon – anonymize the IP addresses"
---

<p><code>nfanon</code> – anonymize the IP addresses</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>nfanon</code></td> <td><code>-r</code> <var>path</var> [<code>-w</code> <var>nffile</var>] <code>-K</code> <var>key</var> [<code>-q</code>] [<code>-h</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>nfanon</code> anonimizes all IP addresses ( src, dst, next hop, router IP etc. ) in the netflow records using the CryptoPAn (Cryptography-based Prefix-preserving Anonymization) module. The key -K is used to initialize the Rijndael cipher. The key is either a 32 character string, or a 64 hex digit string starting with 0x. See https://en.wikipedia.org/wiki/Crypto-PAn for more information on CryptoPAn.</p>
<p>The source specified by argument <code>-r</code> <var>path</var> may point to a single nfdump file or to a directory containing many nfdump files. All files in a directory are processed recursively.</p>
<p>If the output argument <code>-w</code> <var>nffile</var> is given, all anonimized records are written into that single file, even if the source is a directory. If no argument <code>-w</code> is specified, <code>nfanon</code> overwrites the original source file with the anonymized flow records. If the source is a directory, each flow file is anonymized respectively.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-r</code> <var>path</var></dt> 
<dd>Path to read flow files to anonymize. Path may point to a single file or a directory containing many flow files.</dd> 
<dt>[<code>-w</code> <var>nffile</var>]</dt> 
<dd>File name to write anonymized flow records to. If this argument is missing, the source file name is taken, which means the original file is overwritten.</dd> 
<dt><code>-k</code> <var>key</var></dt> 
<dd><var>key</var> is either a 32 character string, or a 64 char hex string starting with 0x. This key is used to initialize the anonymizer.</dd> 
<dt><code>-q</code></dt> 
<dd><code>nfanon</code> prints the file name to be processed and an actifivy spinner. This option disables both.</dd> 
<dt><code>-h</code></dt> 
<dd>Print help text to stdout and exit.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To create a random 64 character hex string you may use the following command:</p>
<p><code>% xxd -u -l 32 -p -c 64 /dev/urandom</code></p><p>Use the resulting output as key, prepended with 0x as -K argument.</p><h2>RETURN VALUES</h2>
<p><code>nfanon</code> returns 0 on success and 255 otherwise.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-nfdump/">nfdump</a>(1)</p>
