---
title: "xdp-loader(8)"
name: "xdp-loader"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xdp-loader/"
description: "xdp-loader – an XDP program loader"
---

<p>xdp-loader – an XDP program loader</p> <h2>SYNOPSIS</h2>
<p>XDP-loader is a simple loader for XDP programs with support for attaching multiple programs to the same interface. To achieve this it exposes the same load and unload semantics exposed by the libxdp library. See the libxdp(3) man page for details of how this works, and what kernel features it relies on.</p><h3>Running xdp-loader</h3><p>The syntax for running xdp-loader is:</p><pre><code>xdp-loader COMMAND [options]
Where COMMAND can be one of:
       load        - load an XDP program on an interface
       unload      - unload an XDP program from an interface
       status      - show current XDP program status
       features    - show XDP features supported by the NIC
       clean       - clean up detached program links in XDP bpffs directory
       help        - show the list of available commands</code></pre><p>Each command, and its options are explained below. Or use xdp-loader COMMAND --help to see the options for each command.</p><h2>The LOAD command</h2>
<p>The <i>load</i> command loads one or more XDP programs onto an interface.</p>

<p>The syntax for the <i>load</i> command is:</p>

<p><i>xdp-loader load [options] &lt;ifname&gt; &lt;programs&gt;</i></p>

<p>Where <i>&lt;ifname&gt;</i> is the name of the interface to load the programs onto, and the <i>&lt;programs&gt;</i> is one or more file names containing XDP programs. The programs will be loaded onto the interface in the order of their preference, as specified by the program metadata (see <b>libxdp(3)</b>).</p>

<p>The supported options are:</p> <h3>-m, --mode &lt;mode&gt;</h3>
<p>Specifies which mode to load the XDP program to be loaded in. The valid values are 'native', which is the default in-driver XDP mode, 'skb', which causes the so-called <i>skb mode</i> (also known as <i>generic XDP</i>) to be used, 'hw' which causes the program to be offloaded to the hardware, or 'unspecified' which leaves it up to the kernel to pick a mode (which it will do by picking native mode if the driver supports it, or generic mode otherwise). Note that using 'unspecified' can make it difficult to predict what mode a program will end up being loaded in. For this reason, the default is 'native'. Note that hardware with support for the 'hw' mode is rare: Netronome/Corigine cards (using the 'nfp' driver) are the only devices with support for this in the mainline Linux kernel.</p> <h3>-p, --pin-path &lt;path&gt;</h3>
<p>This specifies a root path under which to pin any maps that define the 'pinning' attribute in their definitions. This path must be located on a <i>bpffs</i> file system. If not set, maps will not be pinned, even if they specify pinning in their definitions. When pinning maps, if the pinned location for a map already exist, the map pinned there will be reused if it is compatible with the type of the map being loaded.</p> <h3>-s, --section &lt;section&gt;</h3>
<p>Specify which ELF section to load the XDP program(s) from in each file. The default is to use the first program in each file. If this option is set, it applies to all programs being loaded.</p> <h3>-n, --prog-name &lt;prog_name&gt;</h3>
<p>Specify which BPF program with the name to load the XDP program(s) from in each file. The default is to use the first program in each file. Only one of --section and --prog-name may be specified. If this option is set, it applies to all programs being loaded.</p> <h3>-P, --prio &lt;priority&gt;</h3>
<p>Specify the priority to load the XDP program(s) with (this affects the order of programs running on the interface). The default is to use the value from the metadata in the program ELF file, or a value of 50 if the program has no such metadata. If this option is set, it applies to all programs being loaded.</p> <h3>-A, --actions &lt;actions&gt;</h3>
<p>Specify the &quot;chain call actions&quot; of the loaded XDP program(s). These are the XDP actions that will cause the next program loaded on the interface to be called, instead of returning immediately. The default is to use the value set in the metadata in the program ELF file, or XDP_PASS if no such metadata is set. If this option is set, it applies to all programs being loaded.</p> <h3>-v, --verbose</h3>
<p>Enable debug logging. Specify twice for even more verbosity.</p> <h3>-h, --help</h3>
<p>Display a summary of the available options</p> <h2>The UNLOAD command</h2>
<p>The <i>unload</i> command is used for unloading programs from an interface.</p>

<p>The syntax for the <i>unload</i> command is:</p>

<p><i>xdp-loader unload [options] &lt;ifname&gt;</i></p>

<p>Where <i>&lt;ifname&gt;</i> is the name of the interface to load the programs onto. Either the <i>--all</i> or <i>--id</i> options must be used to specify which program(s) to unload.</p>

<p>The supported options are:</p> <h3>-i, --id &lt;id&gt;</h3>
<p>Unload a single program from the interface by ID. Use <i>xdp-loader status</i> to obtain the ID of the program being unloaded. If this program is the last program loaded on the interface, the dispatcher program will also be removed, which makes the operation equivalent to specifying <i>--all</i>.</p> <h3>-a, --all</h3>
<p>Unload all XDP programs on the interface, as well as the multi-program dispatcher.</p> <h3>-v, --verbose</h3>
<p>Enable debug logging. Specify twice for even more verbosity.</p> <h3>-h, --help</h3>
<p>Display a summary of the available options</p> <h2>The STATUS command</h2>
<p>The <i>status</i> command displays a list of interfaces in the system, and the XDP program(s) loaded on each interface. For each interface, a list of programs are shown, with the run priority and &quot;chain actions&quot; for each program. See the section on program metadata for the meaning of this metadata.</p> <h3>-v, --verbose</h3>
<p>Enable debug logging. Specify twice for even more verbosity.</p> <h3>-h, --help</h3>
<p>Display a summary of the available options</p> <h2>The FEATURES command</h2>
<p>The <i>features</i> command displays the XDP features supported by the NIC.</p>

<p>Currently supported XDP features are:</p> <h3>NETDEV_XDP_ACT_BASIC</h3>
<p>The networking device has basic support for running XDP programs, and can handle the base set of return codes (XDP_ABORTED, XDP_DROP, XDP_PASS, XDP_TX).</p> <h3>NETDEV_XDP_ACT_REDIRECT</h3>
<p>The network device supports handling the XDP_REDIRECT return code. This means packets can be redirected from this device by XDP.</p> <h3>NETDEV_XDP_ACT_NDO_XMIT</h3>
<p>The networking interfaces implements the ndo_xdp_xmit callback. This means packets can be redirected to this device by XDP.</p> <h3>NETDEV_XDP_ACT_XSK_ZEROCOPY</h3>
<p>The networking device supports AF_XDP in zero copy mode.</p> <h3>NETDEV_XDP_ACT_HW_OFFLOAD</h3>
<p>The networking device supports XDP hw offloading.</p> <h3>NETDEV_XDP_ACT_RX_SG</h3>
<p>The networking device supports non-linear XDP frames on the receive side. This means XDP can be used with big MTUs on this device (if the XDP program is compiled with fragments support)</p> <h3>NETDEV_XDP_ACT_NDO_XMIT_SG</h3>
<p>The networking device supports non-linear XDP frames on the transmit side. This means non-linear frames can be redirected to this device.</p> <h2>The CLEAN command</h2>
<p>The syntax for the <i>clean</i> command is:</p>

<p><i>xdp-loader clean [options] [ifname]</i></p>

<p>The <i>clean</i> command cleans up any detached program links in the XDP bpffs directory. When a network interface disappears, any programs loaded in software mode (e.g. skb, native) remain pinned in the bpffs directory, but become detached from the interface. These need to be unlinked from the filesystem. The <i>clean</i> command takes an optional interface parameter to only unlink detached programs corresponding to the interface. By default, all detached programs for all interfaces are unlinked.</p>

<p>The supported options are:</p> <h3>-v, --verbose</h3>
<p>Enable debug logging. Specify twice for even more verbosity.</p> <h3>-h, --help</h3>
<p>Display a summary of the available options</p> <h2>Examples</h2>
<p>To load an XDP program on the eth0 interface simply do:</p>
 <pre># xdp-loader load eth0 xdp_drop.o
# xdp-loader status
CURRENT XDP PROGRAM STATUS:
Interface        Prio  Program name     Mode     ID   Tag               Chain actions
-------------------------------------------------------------------------------------
lo               &lt;no XDP program&gt;
eth0                   xdp_dispatcher   native   50   d51e469e988d81da
 =&gt;              50    xdp_drop                  55   57cd311f2e27366b  XDP_PASS
<i></i></pre> 
<p>Which shows that a dispatcher program was loaded on the interface, and the xdp_drop program was installed as the first (and only) component program after it. In this instance, the program does not specify any of the metadata above, so the defaults (priority 50 and XDP_PASS as its chain call action) was used.</p>

<p>To use the automatic map pinning, include the <i>pinning</i> attribute into the map definition in the program, something like:</p>
 <pre>struct {
        __uint(type, BPF_MAP_TYPE_ARRAY);
        __uint(max_entries, 10);
        __type(key, __u32);
        __type(value, __u64);
        __uint(pinning, LIBBPF_PIN_BY_NAME);
} my_map SEC(&quot;.maps&quot;);
<i></i></pre> 
<p>And load it with the <i>--pin-path</i> attribute:</p>
 <pre># xdp-loader load eth0 my_prog.o --pin-path /sys/fs/bpf/my-prog
<i></i></pre> 
<p>This will pin the map at <i>/sys/fs/bpf/my-prog/my_map</i>. If this already exists, the pinned map will be reused instead of creating a new one, which allows different BPF programs to share the map.</p> <h2>SEE ALSO</h2>
<p><i>libxdp(3)</i> for details on the XDP loading semantics and kernel compatibility requirements.</p> <h2>BUGS</h2>
<p>Please report any bugs on Github: <i>https://github.com/xdp-project/xdp-tools/issues</i></p> <h2>AUTHOR</h2>
<p>xdp-loader and this man page were written by Toke Høiland-Jørgensen.</p>
