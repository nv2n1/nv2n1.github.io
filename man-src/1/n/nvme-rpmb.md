---
title: "nvme-rpmb(1)"
name: "nvme-rpmb"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-rpmb/"
description: "nvme-rpmb – Send RPMB commands to an NVMe device"
---

<p>nvme-rpmb – Send RPMB commands to an NVMe device</p> <h2>SYNOPSIS</h2>
<pre><code>nvme rpmb &lt;device&gt; [--cmd=&lt;command&gt; | -c &lt;command&gt;]
                        [--msgfile=&lt;data-file&gt; | -f &lt;data-file&gt;]
                        [--keyfile=&lt;key-file&gt; | -g &lt;key-file&gt;]
                        [--key=&lt;key&gt; | -k &lt;key&gt;] [--msg=&lt;data&gt; | -d &lt;data&gt;]
                        [--address=&lt;offset&gt; | -o &lt;offset&gt;]
                        [--blocks=&lt;512 byte sectors&gt; | -b &lt;sectors&gt;]
                        [--target=&lt;target-id&gt; | -t &lt;id&gt;]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, send an nvme rpmb command and provide the results.</p>
<p>The &lt;device&gt; parameter is mandatory and NVMe character device (ex: /dev/nvme0) must be specified. If the given device supports RPMB targets, command given with --cmd or -c option shall be sent to the controller. If given NVMe device doesn’t support RPMB targets, a message indicating the same shall be printed along with controller register values related RPMB.</p> <h2>OPTIONS</h2>
<p>-c &lt;command&gt;, --cmd=&lt;command&gt;</p>
<p>RPMB command to be sent to the device. It can be one of the following</p> <pre>info          - print information regarding supported RPMB targets and
                access and total sizes. No further arguments are required</pre>  <pre>program-key   - program 'key' specified with -k option or key read from
                file specified with --keyfile option to the specified
                RPMB target given with --target or -t options. As per
                spec, this is one time action which can't be undone.</pre>  <pre>read-counter  - Read 'write counter' of specified RPMB target. The
                counter value read is printed onto STDOUT</pre>  <pre>read-config   - Read 512 bytes of device configuration block data of
                specified RPMB target of the NVMe device. The data read
                is written to input file specified with --msgfile or -f
                option.
write-config  - Write 512 byes of device configuration block data
                from file specified by --msgfile or -f options to the
                RPMB target specified with --target or -t options.</pre>  <pre>read-data     - Supports authenticated data reading from specified
                RPMB target (--target or -t option) at given offset
                specified with --address or -o option, using key
                specified using --keyfile or -k options. --blocks or
                -o option should be given to read the amount of data
                to be read in 512 byte blocks.</pre>  <pre>write-data    - Supports authenticated data writing to specified RPMB
                target (--target or -t option) at given offset
                specified with --address or -o option, using key
                specified using --keyfile or -k options. --blocks or
                -o option should be given to indicate amount of data
                to be written in 512 byte blocks.</pre>  <pre>For data transfer (read/write) commands, if the specified size is not
within the total size supported by a target, the request is failed
nvme-rpmb without sending it to device. RPMB target 0 is used as the
default target if --target or -t is not specified. 0x0 is used as the
default address if no -address or -o option is specified,</pre> <p>-t &lt;target&gt;, --target=&lt;target&gt;</p>
<p>RPMB target id. This should be one of the supported RPMB targets as reported by <i>info</i> command. If nothing is given, default of 0 is used as RPMB target.</p>
<p>-k &lt;key&gt;, --key=&lt;key&gt;, -g &lt;key-file&gt;, --keyfile=&lt;key-file&gt;</p>
<p>Authentication key to be used for read/write commands. This should have been already programmed by <i>program-key</i> command for given target. Key can be specified on command line using --key or -k options. Key can also be specified using file argument specified with --keyfile or -g options.</p>
<p>-f &lt;data-file&gt;, --msgfile=&lt;data-file&gt;</p>
<p>Name of the file to be used for data transfer commands (read or write). For read command, if an existing file is specified, it will be appended.</p>
<p>-d &lt;data&gt;, --msg=&lt;data&gt;</p>
<p>These options provide the data on the command line itself.</p>
<p>-o &lt;offset&gt;, --address=&lt;offset&gt;</p>
<p>The address (in 512 byte sector offset from 0) to be used for data transfer commands (read or write) for a specified RPMB target.</p>
<p>-b, --blocks=&lt;sectors&gt;</p>
<p>The size in 512 byte sectors to be used for data transfer commands (read or write) for a specified RPMB target.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>•Print RPMB support information of an NVMe device</p> <pre># nvme rpmb /dev/nvme0 --cmd=info</pre> 
<p>•Program <i>SecretKey</i> as authentication key for target 1</p> <pre># nvme rpmb /dev/nvme0 --cmd=program-key -key='SecretKey' --target=1</pre> 
<p>•Read current write counter of RPMB target 0</p> <pre># nvme rpmb /dev/nvme0 --cmd=read-counter --target=0</pre> 
<p>•Read configuration data block of target 2 into config.bin file</p> <pre># nvme rpmb /dev/nvme0 --cmd=read-config --target=2 -f config.bin</pre> 
<p>•Write 200 blocks of (512 bytes) from input.bin onto target 0</p> <pre># nvme rpmb /dev/nvme0 -c write-data -t 0 -f input.bin -b 200 -k 'SecretKey'</pre> 
<p>•Read 200 blocks of (512 bytes) from target 2, at offset 0x100 and save the</p>

<p>•data onto output.bin</p> <pre># nvme rpmb /dev/nvme0 -c read-data -t 2 -f out.bin -b 200 -o 0x100</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
