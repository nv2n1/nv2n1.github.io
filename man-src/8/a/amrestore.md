---
title: "amrestore(8)"
name: "amrestore"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amrestore/"
description: "amrestore – low-level data-extraction from Amanda volumes"
---

<p>amrestore – low-level data-extraction from Amanda volumes</p> <h2>SYNOPSIS</h2>
<p>amrestore [--config config] [-r | -c | -C] [-b blocksize] [-f filenum] [-l label] [-p] [-h] [--exact-match] [--continue-on-filter-error] [-o configoption...] [{changerspec} | {[--holding] holdingfile}] [hostname [ diskname [ datestamp [ hostname [ diskname [ datestamp ... ] ] ] ] ]]</p><p>Note that this is the only Amanda command which does not take a configuration name as its first argument.</p><h2>DESCRIPTION</h2>
<p><i>Amrestore</i> is a very low-level tool for extracting data from Amanda volumes. It does not consult any catalog information or other metadata, basing its operations only on the headers found on the volume. This makes it an appropriate tool for bare-metal restores of an Amanda server, or other situations where the catalog is not available.</p>
<p>See <b><a href="/docs/linux/man/8-amfetchdump/">amfetchdump</a></b>(8) and <b><a href="/docs/linux/man/8-amrecover/">amrecover</a></b>(8) for higher-level recoveries.</p>
<p>The tool does not reassemble split dumps, but can uncompress compressed dumps. Note that decompression may fail for split parts after the first. If this occurs, extract the parts without decompressing, concatenate them, and decompress the result.</p>
<p>Data is restored from the current volume in <i>changerspec</i>, or from the holding file <i>holdingfile</i>. In most cases, <i>changerspec</i> will name a particular device, e.g., tape:/dev/nst0 or s3:mybucket/tape-1.</p>
<p>Only dumps matching the dump specification beginning with <i>hostname</i> are extracted. If no specification is given, every file on the volume (or the entire holdingfile) is restored. See the &quot;DUMP SPECIFICATIONS&quot; section of <b><a href="/docs/linux/man/7-amanda-match/">amanda-match</a></b>(7) for more information.</p>
<p>Unless <b>-p</b> is used, candidate backup images are extracted to files in the current directory named: hostname.diskname.datestamp.dumplevel</p> <h2>OPTIONS</h2>
<p><b>-b </b><b></b><i>blocksize</i></p>
<p>Use the given blocksize to read the volume. The default is defined by the device.</p>
<p><b>-f </b><b></b><i>filenum</i></p>
<p>Seek to file <i>filenum</i> before beginning the restore operation.</p>
<p><b>-l </b><b></b><i>label</i></p>
<p>Check that the volume has label <i>label</i>.</p>
<p><b>-p</b></p>
<p>Pipe the first matching file to standard output. This is typically used in a shell pipeline to send the data to a process like <b>tar</b> for extraction.</p>
<p><b>-c</b>, <b>-C</b></p>
<p>If the file is not already compressed, compress it using the fastest (<b>-c</b>) or best (<b>-C</b>) compression algorithm. Note that <b>amrestore</b> will not re-compress an already-compressed file. Without either of these options, <b>amrestore</b> will automatically uncompress any compressed files. This option is useful when the destination disk is small.</p>
<p><b>-h</b></p>
<p>Include 32k headers on all output files, similar to a holding file. This header can be read by another application or utility (see <b>Amanda::Header</b>) during the next phase of processing.</p>
<p><b>-r</b></p>
<p>Output raw files. This is similar to <b>-h</b>, but also disables any automatic decompression and/or decryption. Output file names will have a .RAW extension.</p>
<p><b>--exact-match</b></p>
<p>The host and disk are parsed as exact values.</p>
<p><b>--continue-on-filter-error</b></p>
<p>continue to the next dump if a filter (decompression/decryption) fail.</p>
<p><b>-o </b><b></b><i>configoption</i></p>
<p>See the &quot;CONFIGURATION OVERRIDE&quot; section in <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8).</p> <h2>EXAMPLES</h2>
<p>The following does an interactive restore of disk <i>rz3g</i> from host <i>seine</i>, to restore particular files. Note the use of the <i>b</i> option to <i>restore</i>, which causes it to read in units of two 512-byte blocks (1 Kbyte) at a time. This helps keep it from complaining about short reads.</p>
<pre>  amrestore -p /dev/nrmt9 seine rz3g | tar -xv</pre>
<p>The next example extracts all backup images for host <i>seine</i>. This is a typical way to extract all data for a host after a disk crash.</p>
<pre>  amrestore /dev/nrmt9 seine</pre>
<p>If the backup datestamp in the above example is 20070125 and <i>seine</i> has level 0 backups of disks <i>rz1a</i> and <i>rz1g</i> on the tape, these files will be created in the current directory:</p>
<pre>  seine.rz1a.19910125.0
  seine.rz1g.19910125.0</pre>
<p>You may also use <b>amrestore</b> to extract a backup image from a holding disk file that has not yet been flushed to tape:</p>
<pre>  amrestore -p /amanda/20001119/seine.rz1a.2 | tar -xv</pre> <h2>CAVEATS</h2>
<p><b>GNU-tar</b> must be used to restore files from backup images created with the GNUTAR dumptype. Vendor tar programs sometimes fail to read GNU Tar images.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/7-amanda-match/">amanda-match</a></b>(7), <b><a href="/docs/linux/man/8-amfetchdump/">amfetchdump</a></b>(8), <b><a href="/docs/linux/man/8-amrecover/">amrecover</a></b>(8)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHORS</h2>
<p><b>James da Silva</b> &lt;jds@amanda.org&gt;</p>
<p><b>Stefan G. Weichinger</b> &lt;sgw@amanda.org&gt;</p>
<p><b>Dustin J. Mitchell</b> &lt;dustin@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
