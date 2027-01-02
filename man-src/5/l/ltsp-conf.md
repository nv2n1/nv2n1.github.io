---
title: "ltsp.conf(5)"
name: "ltsp-conf"
section: "5"
letter: "l"
url: "/docs/linux/man/5-ltsp-conf/"
description: "ltsp.conf – client configuration file for LTSP"
---

<p><b>ltsp.conf</b> - client configuration file for LTSP</p>
 <h2>SYNOPSIS</h2>
<p>The LTSP client configuration file is placed at /etc/ltsp/ltsp.conf and it loosely follows the .ini format. It is able to control various settings of the LTSP server and clients. After each ltsp.conf modification, the ltsp initrd command needs to be run so that it's included in the additional ltsp.img initrd that is sent when the clients boot.</p><h2>CREATION</h2>
<p>To create an initial ltsp.conf, run the following command:</p>

<pre>install -m 0660 -g sudo /usr/share/ltsp/common/ltsp/ltsp.conf /etc/ltsp/ltsp.conf
</pre>

<p>The optional <b>-g sudo</b> parameter allows users in the sudo group to edit ltsp.conf with any editor (e.g. gedit) without running sudo.</p>
 <h2>SYNTAX</h2>
<p>Open and view the /etc/ltsp/ltsp.conf file that you just created, so that it's easier to understand its syntax.</p>

<p>The configuration file is separated into sections:</p>
<ul> <li>The special [server] section is evaluated only by the ltsp server.</li> <li>The special [common] section is evaluated by both the server and ltsp clients.</li> <li>In the special [clients] section, parameters for all clients can be defined. Most ltsp.conf parameters should be placed there.</li> <li>MAC address, IP address, or hostname sections can be used to apply settings to specific clients. Those support globs, for example [192.168.67.*].</li> <li>It's also possible to group parameters into named sections like [crt_monitor] in the example, and reference them from other sections with the INCLUDE= parameter.</li> <li>Advanced users may also use [applet/host] sections, for example [initrd-bottom/library*] would be evaluated by the <b>ltsp initrd-bottom</b> applet only for clients that have a hostname that starts with &quot;library&quot;.  </li>
</ul>
<p>The ltsp.conf configuration file is internally transformed into a shell script, so all the shell syntax rules apply, except for the sections headers which are transformed into functions.</p>

<p>This means that you must not use spaces around the &quot;=&quot; sign, and that you may write comments using the &quot;#&quot; character.</p>

<p>The <b>ltsp initrd</b> command does a quick syntax check by running <b>sh -n /etc/ltsp/ltsp.conf</b> and aborts if it detects syntax errors.</p>
 <h2>PARAMETERS</h2>
<p>The following parameters are currently defined; an example is given in each case.</p>
<dl> 
<dt><b>ADD_IMAGE_EXCLUDES</b>=<i>&quot;/etc/ltsp/add-image.excludes&quot;</i></dt> 
 
<dt><b>OMIT_IMAGE_EXCLUDES</b>=<i>&quot;home/*&quot;</i></dt> 
<dd>Add or omit items to the <b>ltsp image</b> exclusion list. Some files and directories shouldn't be included in the generated image. The initial list is defined in /usr/share/ltsp/server/image/image.excludes. It can be completely overridden by creating /etc/ltsp/image.excludes. ADD_IMAGE_EXCLUDES and OMIT_IMAGE_EXCLUDES can finetune the list by adding or removing lines to it. They can either be filenames or multiline text.  </dd> 
<dt><b>AUTOLOGIN</b>=<i>&quot;user01&quot;</i></dt> 
 
<dt><b>RELOGIN</b>=<i>0|1</i></dt> 
 
<dt><b>GDM3_CONF</b>=<i>&quot;WaylandEnable=false&quot;</i></dt> 
 
<dt><b>LIGHTDM_CONF</b>=<i>&quot;greeter-hide-users=true&quot;</i></dt> 
 
<dt><b>SDDM_CONF</b>=<i>&quot;/etc/ltsp/sddm.conf&quot;</i></dt> 
<dd>Configure the display manager to log in this user automatically. If SSHFS is used, the PASSWORDS_x parameter (see below) must also be provided. AUTOLOGIN can be a simple username like &quot;user01&quot;, or it can be a partial regular expression that transforms a hostname to a username. For example, AUTOLOGIN=&quot;pc/guest&quot; means &quot;automatically log in as guest01 in pc01, as guest02 in pc02 etc&quot;. Setting RELOGIN=0 will make AUTOLOGIN work only once. Finally, the *_CONF parameters can be either filenames or direct text, and provide a way to write additional content to the generated display manager configuration.  </dd> 
<dt><b>CRONTAB_x</b>=<i>&quot;30 15 * * * root poweroff&quot;</i></dt> 
<dd>Add a line in crontab. The example powers off the clients at 15:30.  </dd> 
<dt><b>CUPS_SERVER</b>=<i>&quot;$SERVER&quot;</i></dt> 
<dd>Set the CUPS server in the client /etc/cups/client.conf. Defaults to $SERVER. You're supposed to also enable printer sharing on the server by running <b>cupsctl _share_printers=1</b> or <b>system-config-printer</b> or by visiting http://localhost:631. Then all printers can be managed on the LTSP server. Other possible values are CUPS_SERVER=&quot;localhost&quot;, when a printer is connected to a client, or CUPS_SERVER=&quot;ignore&quot;, to skip CUPS server handling.  </dd> 
<dt><b>DEBUG_LOG</b>=<i>0|1</i></dt> 
<dd>Write warnings and error messages to /run/ltsp/debug.log. Defaults to 0.  </dd> 
<dt><b>DEBUG_SHELL</b>=<i>0|1</i></dt> 
<dd>Launch a debug shell when errors are detected. Defaults to 0.  </dd> 
<dt><b>DEFAULT_IMAGE</b>=<i>&quot;x86_64&quot;</i></dt> 
 
<dt><b>KERNEL_PARAMETERS</b>=<i>&quot;nomodeset noapic&quot;</i></dt> 
 
<dt><b>MENU_TIMEOUT</b>=<i>&quot;5000&quot;</i></dt> 
<dd>These parameters can be defined under [mac:address] sections in ltsp.conf, and they are used by <b>ltsp ipxe</b> to generate the iPXE menu. They control the default menu item, the additional kernel parameters and the menu timeout for each client. They can also be defined globally under [server].  </dd> 
<dt><b>DISABLE_SESSION_SERVICES</b>=<i>&quot;evolution-addressbook-factory obex&quot;</i></dt> 
 
<dt><b>DISABLE_SYSTEM_SERVICES</b>=<i>&quot;anydesk teamviewerd&quot;</i></dt> 
 
<dt><b>KEEP_SESSION_SERVICES</b>=<i>&quot;at-spi-dbus-bus&quot;</i></dt> 
 
<dt><b>KEEP_SYSTEM_SERVICES</b>=<i>&quot;apparmor ssh&quot;</i></dt> 
 
<dt><b>MASK_SESSION_SERVICES</b>=<i>&quot;gnome-software-service update-notifier&quot;</i></dt> 
 
<dt><b>MASK_SYSTEM_SERVICES</b>=<i>&quot;apt-daily apt-daily-upgrade rsyslog&quot;</i></dt> 
<dd>Space separated lists of services to disable, permit or mask on LTSP clients. They mostly correspond to <b>systemctl disable/mask [--user]</b> invocations. Setting these ltsp.conf parameters adds or omits items from the default lists that are defined in <b>/usr/share/ltsp/client/init/56-services.sh</b>. Disabled services can be started on demand by e.g. dbus or socket activation, while masked services need to be manually unmasked first. Currently, MASK_SESSION_SERVICES also deletes the non-systemd user services from /etc/xdg/autostart.  </dd> 
<dt><b>DNS_SERVER</b>=<i>&quot;8.8.8.8 208.67.222.222&quot;</i></dt> 
<dd>Specify the DNS servers for the clients.  </dd> 
<dt><b>FSTAB_x</b>=<i>&quot;server:/home /home nfs defaults,nolock 0 0&quot;</i></dt> 
<dd>All parameters that start with FSTAB_ are sorted and then their values are written to /etc/fstab at the client init phase.  </dd> 
<dt><b>HOSTNAME</b>=<i>&quot;pc01&quot;</i></dt> 
<dd>Specify the client hostname. Defaults to &quot;ltsp%{IP}&quot;. HOSTNAME may contain the %{IP} pseudovariable, which is a sequence number calculated from the client IP and the subnet mask, or the %{MAC} pseudovariable, which is the MAC address without the colons.  </dd> 
<dt><b>HOSTS_x</b>=<i>&quot;192.168.67.10 nfs-server&quot;</i></dt> 
<dd>All parameters that start with HOSTS_ are sorted and then their values are written to /etc/hosts at the client init phase.  </dd> 
<dt><b>IMAGE_TO_RAM</b>=<i>0|1</i></dt> 
<dd>Specifying this option under the [clients] section copies the rootfs image to RAM during boot. That makes clients less dependent on the server, but they must have sufficient memory to fit the image.  </dd> 
<dt><b>INCLUDE</b>=<i>&quot;other-section&quot;</i></dt> 
<dd>Include another section in this section.  </dd> 
<dt><b>LOCAL_SWAP</b>=<i>0|1</i></dt> 
<dd>Activate local swap partitions. Defaults to 1.  </dd> 
<dt><b>MULTISEAT</b>=<i>0|1</i></dt> 
 
<dt><b>UDEV_SEAT_n_x</b>=<i>&quot;*/usb?/?-[2,4,6,8,10,12,14,16,18]/*&quot;</i></dt> 
<dd>MULTISEAT=1 tries to autodetect if an LTSP client has two graphics cards and to automatically split them along with the USB ports into two seats. Optional lines like <b>UDEV_SEAT_1_SOUND=&quot;*/sound/card1*&quot;</b> can be used to finetune the udev rules that will be generated and placed in a file named /etc/udev/rules.d/72-ltsp-seats.rules.  </dd> 
<dt><b>NAT</b>=<i>0|1</i></dt> 
<dd>Only use this under the [server] section. Normally, <b>ltsp service</b> runs when the server boots and detects if a server IP is 192.168.67.1, in which case it automatically enables IP forwarding for the clients to be able to access the Internet in dual NIC setups. But if there's a chance that the IP isn't set yet (e.g. disconnected network cable), setting NAT=1 enforces that.  </dd> 
<dt><b>OMIT_FUNCTIONS</b>=<i>&quot;pam_main mask_services_main&quot;</i></dt> 
<dd>A space separated list of function names that should be omitted. The functions specified here will not be executed when called. This option can be specified in any [section].  </dd> 
<dt><b>PASSWORDS_x</b>=<i>&quot;teacher/cXdlcjEyMzQK [a-z][-0-9]*/MTIzNAo= guest[^:]*/&quot;</i></dt> 
<dd>A space separated list of regular expressions that match usernames, followed by slash and base64-encoded passwords. At boot, <b>ltsp init</b> writes those passwords for the matching users in /etc/shadow, so that then pamltsp can pass them to SSH/SSHFS. The end result is that those users are able to login either in the console or the display manager by just pressing [Enter] at the password prompt. <br/> Passwords are base64-encoded to prevent over-the-shoulder spying and to avoid the need for escaping special characters. To encode a password in base64, run <b>base64</b>, type a single password, and then Ctrl+D. <br/> In the example above, the teacher account will automatically use &quot;qwer1234&quot; as the password, the a1-01, b1-02 etc students will use &quot;1234&quot;, and the guest01 etc accounts will be able to use an empty password without even authenticating against the server; in this case, SSHFS can't be used, /home should be local or NFS.  </dd> 
<dt><b>POST_APPLET_x</b>=<i>&quot;ln -s /etc/ltsp/xorg.conf /etc/X11/xorg.conf&quot;</i></dt> 
<dd>All parameters that start with POST_ and then have an ltsp client applet name are sorted and their values are executed after the main function of that applet. See the ltsp(8) man page for the available applets. The usual place to run client initialization commands that don't need to daemonize is POST_INIT_x.  </dd> 
<dt><b>PRE_APPLET_x</b>=<i>&quot;debug_shell&quot;</i></dt> 
<dd>All parameters that start with PRE_ and then have an ltsp client applet name are sorted and their values are executed before the main function of that applet.  </dd> 
<dt><b>PWMERGE_SUR</b>=, <b>PWMERGE_SGR</b>=, <b>PWMERGE_DGR</b>=, <b>PWMERGE_DUR</b>=</dt> 
<dd>Normally, all the server users are listed on the client login screens and are permitted to log in. To exclude some of them, define one or more of those regular expressions. For more information, read /usr/share/ltsp/client/login/pwmerge. For example, if you name your clients pc01, pc02 etc, and your users a01, a02, b01, b02 etc, then the following line only shows/allows a01 and b01 to login to pc01: <b>PWMERGE_SUR=&quot;.*%{HOSTNAME#pc}&quot;</b>  </dd> 
<dt><b>REMOTEAPPS</b>=<i>&quot;users-admin mate-about-me&quot;</i></dt> 
<dd>Register the specified applications as remoteapps, so that they're executed on the LTSP server via <b>ssh -X</b> instead of on the clients. For more information, see <b>ltsp-remoteapps(8)</b>.  </dd> 
<dt><b>RPI_IMAGE</b>=<i>&quot;raspios&quot;</i></dt> 
<dd>Select this LTSP image to boot Raspberry Pis from. This symlinks all $BASE_DIR/$RPI_IMAGE/boot/* files directly under $TFTP_DIR when <b>ltsp kernel $RPI_IMAGE</b> is called. See the Raspberry Pi OS documentation page ⟨https://ltsp.org/docs/installation/raspios⟩ for more information.  </dd> 
<dt><b>SEARCH_DOMAIN</b>=<i>&quot;ioa.sch.gr&quot;</i></dt> 
<dd>A search domain to add to resolv.conf and to /etc/hosts. Usually provided by DHCP.  </dd> 
<dt><b>SERVER</b>=<i>&quot;192.168.67.1&quot;</i></dt> 
<dd>The LTSP server is usually autodetected; it can be manually specified if there's need for it.  </dd> 
<dt><b>X_DRIVER</b>=<i>&quot;vesa&quot;</i></dt> 
 
<dt><b>X_HORIZSYNC</b>=<i>&quot;28.0-87.0&quot;</i></dt> 
 
<dt><b>X_MODELINE</b>=<i>'&quot;1024x768_85.00&quot; 94.50 1024 1096 1200 1376 768 771 775 809 -hsync +vsync'</i></dt> 
 
<dt><b>X_MODES</b>=<i>'&quot;1024x768&quot; &quot;800x600&quot; &quot;640x480&quot;'</i></dt> 
 
<dt><b>X_PREFERREDMODE</b>=<i>&quot;1024x768&quot;</i></dt> 
 
<dt><b>X_VERTREFRESH</b>=<i>&quot;43.0-87.0&quot;</i></dt> 
 
<dt><b>X_VIRTUAL</b>=<i>&quot;800 600&quot;</i></dt> 
<dd>If any of these parameters are set, the /usr/share/ltsp/client/init/xorg.conf template is installed to /etc/X11/xorg.conf, while applying the parameters. Read that template and consult <a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a>(5) for more information. The most widely supported method to set a default resolution is X_MODES. If more parameters are required, create a custom xorg.conf as described in the EXAMPLES section.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To specify a hostname and a user to autologin in a client:</p>

<pre>[3c:07:71:a2:02:e3]
HOSTNAME=pc01
AUTOLOGIN=user01
PASSWORDS_PC01=&quot;user01/cGFzczAxCg==&quot;
</pre>

<p>The password above is &quot;pass01&quot; in base64 encoding. To calculate it, the <b>base64</b> command was run in a terminal:</p>

<pre>base64
pass01
&lt;press Ctrl+D at this point&gt;
cGFzczAxCg==
</pre>

<p>If some clients need a custom xorg.conf file, create it in e.g. <b>/etc/ltsp/xorg-nvidia.conf</b>, and put the following in ltsp.conf to dynamically symlink it for those clients at boot:</p>

<pre>[pc01]
INCLUDE=nvidia
[nvidia]
POST_INIT_LN_XORG=&quot;ln -sf ../ltsp/xorg-nvidia.conf /etc/X11/xorg.conf&quot;
</pre>

<p>Since ltsp.conf is transformed into a shell script and sections into functions, it's possible to directly include code or to call sections at POST_APPLET_x hooks.</p>

<pre>[clients]
# Allow local root logins by setting a password hash for the root user.
# The hash contains $, making it hard to escape in POST_INIT_x=&quot;sed ...&quot;.
# So put sed in a section and call it at POST_INIT like this:
POST_INIT_SET_ROOT_HASH=&quot;section_set_root_hash&quot;
# This is the hash of &quot;qwer1234&quot;; cat /etc/shadow to see your hash.
[set_root_hash]
sed 's|^root:[^:]*:|root:$6$VRfFL349App5$BfxBbLE.tYInJfeqyGTv2lbk6KOza3L2AMpQz7bMuCdb3ZsJacl9Nra7F/Zm7WZJbnK5kvK74Ik9WO2qGietM0:|' -i /etc/shadow
</pre>
 <h2>COPYRIGHT</h2>
<p>Copyright 2019-2022 the LTSP team, see AUTHORS.</p>
 <h2>SEE ALSO</h2>
<p><b>ltsp</b>(8), <b>ltsp-dnsmasq</b>(8), <b>ltsp-image</b>(8), <b>ltsp-info</b>(8), <b>ltsp-initrd</b>(8), <b>ltsp-ipxe</b>(8), <b>ltsp-kernel</b>(8), <b>ltsp-nfs</b>(8), <b>ltsp-remoteapps</b>(8)</p>

<p>Online documentation is available on https://ltsp.org</p>
