---
title: "nvramtool(8)"
name: "nvramtool"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nvramtool/"
description: "nvramtool – read/write coreboot-related information"
---

<p>nvramtool – read/write coreboot-related information</p> <h2>SYNOPSIS</h2>
<pre><code>nvramtool [OPTS] [-n] -r NAME
nvramtool [OPTS] -e NAME
nvramtool [OPTS] -a
nvramtool [OPTS] -w NAME=VALUE
nvramtool [OPTS] -p INPUT_FILE
nvramtool [OPTS] -i
nvramtool [OPTS] -c [VALUE]
nvramtool [OPTS] -l [ARG]
nvramtool [OPTS] -d
nvramtool [OPTS] -Y
nvramtool [OPTS] -b OUTPUT_FILE
nvramtool [OPTS] -B INPUT_FILE
nvramtool [OPTS] -x
nvramtool [OPTS] -X DUMPFILE
nvramtool [OPTS] -v
nvramtool [OPTS] -h</code></pre><h2>DESCRIPTION</h2>
<p><b>nvramtool</b> is a utility for reading/writing coreboot parameters and displaying information from the coreboot table.</p>
<p>The coreboot table resides in low physical memory. It is created at boot time by coreboot, and contains various system information such as the type of mainboard in use. It specifies locations in the CMOS (nonvolatile RAM) where the coreboot parameters are stored.</p>
<p>This program is intended for (x86-based) systems that use coreboot. For information about coreboot, see <br/> https://www.coreboot.org/.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>[-n] -r NAME</b></dt> 
<dd>Show the value of the coreboot parameter given by <b>NAME.</b> If <b>-n</b> is specified, show only the value. Otherwise show both parameter name and value.</dd> 
<dt><b>-e NAME</b></dt> 
<dd>Show all possible values for parameter given by <b>NAME.</b></dd> 
<dt><b>-a</b></dt> 
<dd>Show the names and values for all coreboot parameters.</dd> 
<dt><b>-w NAME=VALUE</b></dt> 
<dd>Assign <b>VALUE</b> to coreboot parameter given by <b>NAME.</b></dd> 
<dt><b>-p INPUT_FILE</b></dt> 
<dd>Assign values to coreboot parameters according to the contents of <b>INPUT_FILE.</b> The format of this file is described below.</dd> 
<dt><b>-i</b></dt> 
<dd>This is similar to the <b>-p</b> option, except that the contents of the input file are taken from standard input.</dd> 
<dt><b>-c [VALUE]</b></dt> 
<dd>If <b>VALUE</b> is present then set the CMOS checksum for the coreboot parameters to <b>VALUE.</b> Otherwise, show the checksum value.</dd> 
<dt><b>-l [ARG]</b></dt> 
<dd>If <b>ARG</b> is present then show information from the coreboot table as specified by <b>ARG.</b> Otherwise show all possible values for <b>ARG.</b></dd> 
<dt><b>-d</b></dt> 
<dd>Do a low-level dump of the coreboot table.</dd> 
<dt><b>-Y</b></dt> 
<dd>Write CMOS layout information to standard output. If redirected to a file, the layout information may be used as input for the <b>'-y LAYOUT_FILE'</b> option (see below).</dd> 
<dt><b>-b OUTPUT_FILE</b></dt> 
<dd>Write the contents of CMOS memory to the binary file <b>OUTPUT_FILE.</b> The first 14 bytes of <b>OUTPUT_FILE</b> do not contain actual CMOS data, and are always written as zeros. This is because the first 14 bytes of the CMOS area do not contain CMOS memory. These bytes are involved with the functioning of the real time clock.</dd> 
<dt><b>-B INPUT_FILE</b></dt> 
<dd>Read binary data from <b>INPUT_FILE</b> and write the data to CMOS memory. The first 14 bytes of <b>INPUT_FILE</b> are skipped and data is written to CMOS starting at the 15th byte of the CMOS area. This is because the first 14 bytes of the CMOS area do not contain CMOS memory. These bytes are involved with the functioning of the real time clock.</dd> 
<dt><b>-x</b></dt> 
<dd>Show a hex dump of all CMOS data. The first 14 bytes of the dump do not contain actual CMOS data, and are always shown as zeros. This is because the first 14 bytes of the CMOS area do not contain CMOS memory. These bytes are involved with the functioning of the real time clock.</dd> 
<dt><b>-X DUMPFILE</b></dt> 
<dd>Read binary data from <b>DUMPFILE</b> (presumably a CMOS dumpfile created using the <b>-b OUTPUT_FILE</b> option) and show a hex dump of the data.</dd> 
<dt><b>-v</b></dt> 
<dd>Show version information for this program.</dd> 
<dt><b>-h</b></dt> 
<dd>Show a help message for this program.</dd>
</dl> <h2>OPTIONS</h2>
<p>In all cases above, <b>[OPTS]</b> evaluates to the following:</p>
<p><b> [-y LAYOUT_FILE | -t]</b></p>
<p>The <b>'-y LAYOUT_FILE'</b> option tells nvramtool to obtain CMOS layout information from the contents of <b>LAYOUT_FILE.</b> Likewise, the <b>'-t'</b> option tells nvramtool to obtain CMOS layout information from the CMOS option table (contained within the coreboot table). If neither option is specified, the CMOS option table is used by default. <b>LAYOUT_FILE</b> follows the format of the <b>cmos.layout</b> files provided by coreboot.</p>
<p>If the coreboot installed on your system was built without specifying <b>CONFIG_HAVE_OPTION_TABLE,</b> then the coreboot table will not contain a CMOS option table. In this case, the <b>'-y LAYOUT_FILE'</b> option must be used.</p>
<p>These two options are silently ignored when used in combination with other options (such as <b>-h,</b> for instance) for which they are not applicable.</p> <h2>FILE FORMAT</h2>
<p>For the <b>-p</b> option, <b>INPUT_FILE</b> must consist of a sequence of lines such that each line is either a blank line, a comment, or an assignment. A blank line consists only of zero or more whitespace characters (spaces and tabs). A comment is constructed as follows:</p>
<p><b> [ws]#[text]</b></p>
<p>Here, <b>[ws]</b> indicates optional whitespace characters and <b>[text]</b> indicates optional text. Blank lines and comments are both ignored. An assignment is constructed as follows:</p>
<p><b> [ws]NAME[ws]=[ws]VALUE[ws]</b></p>
<p>Here, <b>NAME</b> is the name of a coreboot parameter and <b>VALUE</b> is the value that will be assigned to <b>NAME.</b> <b>VALUE</b> is allowed to contain whitespace characters, but it must begin and end with nonwhitespace characters. Note that each comment must appear on a line by itself. If you attempt to add a comment to the end of an assignment, then the comment will be interpreted as part of <b>VALUE.</b> It is useful to observe that the output produced by both the <b>-a</b> and the <b>'[-n] NAME'</b> options (without <b>-n</b> specified) adheres to this file format.</p> <h2>BUGS</h2>
<p>This program does not implement any type of synchronization to ensure that different processes don't stomp on each other when trying to access the nonvolatile RAM simultaneously. Therefore, corruption of the BIOS parameter values may occur if multiple instances of this program are executed concurrently.</p> <h2>AUTHORS</h2>
<p>David S. Peterson &lt;dsp@llnl.gov&gt; &lt;dave_peterson@pobox.com&gt; <br/> Stefan Reinauer &lt;stepan@coresystems.de&gt;</p>
