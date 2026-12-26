---
title: "iscsiadm(8)"
name: "iscsiadm"
section: "8"
letter: "i"
url: "/docs/linux/man/8-iscsiadm/"
description: "iscsiadm – open-iscsi administration utility"
---

<p>iscsiadm – open-iscsi administration utility</p> <h2>SYNOPSIS</h2>
<p>iscsiadm -m discoverydb [-hV] [-d debug_level] [-P printlevel] [-I iface -t type -p ip:port [-lD] ] | [ [-p ip:port -t type] [-o operation] [-n name] [-v value] [-lD] ]</p><p>iscsiadm -m discovery [-hV] [-d debug_level] [-P printlevel] [-I iface] [-t type] [-p ip:port] [-l]</p><p>iscsiadm -m node [-hV] [-d debug_level] [-P printlevel] [-L all,manual,automatic,onboot] [-W] [-U all,manual,automatic,onboot] [-S] [ [-T targetname -p ip:port -I iface] [-l|-u|-R|-s] ] [ [-o operation] [-n name] [-v value] [-p ip:port] ]</p><p>iscsiadm -m session [-hV] [-d debug_level] [-P printlevel] [-r sessionid|sysfsdir [-R] [-u|-s|-o new] ]</p><p>iscsiadm -m iface [-hV] [-d debug_level] [-P printlevel] [-I ifacename | -H hostno|MAC] [ [-o operation] [-n name] [-v value] ] [ -C ping [-a ip] [-b packetsize] [-c count] [-i interval] ]</p><p>iscsiadm -m fw [-d debug_level] [-l] [-W] [-n name] [-v value]</p><p>iscsiadm -m host [-P printlevel] [-H hostno|MAC] [ [-C chap [-x chap_tbl_idx] ] | [-C flashnode [-A portal_type] [-x flashnode_idx] ] | [-C stats] ] [ [-o operation] [-n name] [-v value] ]</p><p>iscsiadm -k priority</p><h2>DESCRIPTION</h2>
<p>The iscsiadm utility is a command-line tool allowing discovery and login to iSCSI targets, as well as access and management of the open-iscsi database.</p>
<p>Open-iscsi does not use the term <i>node</i> as defined by the iSCSI RFC, where a node is a single iSCSI initiator or target. Open-iscsi uses the term <i>node</i> to refer to a portal on a target.</p>
<p>For <i>session</i> mode, a session id (<i>sid</i>) is used. The <i>sid</i> of a session can be found by running <i>iscsiadm -m session -P 1</i>. The session id and sysfs path are not currently persistent and is partially determined by when the session is setup.</p> <h2>NOTES</h2>
<p>Many of the node and discovery operations require that the iSCSI daemon (iscsid) be running. If running on a system that uses systemd, the daemon may start up automatically, if enabled, when needed.</p>
<p>Open-iscsi has two groups of files it needs to store or get access to, while running: the <b>HOMEDIR</b> and the <b>DBROOT</b>. The following describes them:</p>
<dl> 
<dt><b>Home Directory</b></dt> 
<dd>The <i>home directory</i> for open-iscsi is /etc/iscsi. This is where it keeps its configuration file (<i>iscsid.conf</i>) and its initiator name file (<i>initiatorname.iscsi</i>).</dd> 
<dt><b>Database Root Directory</b></dt> 
<dd>The <i>database root directory</i> for open-iscsi is /var/lib/iscsi. This is where it keeps its flat database files, such as its list of <i>node</i>s (see below).</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--ip=</b><i>ipaddr</i><b></b></dt> 
<dd><i>ipaddr</i> can be IPv4 or IPv6.</dd>
<dd>This option is only valid for <i>ping</i> submode.</dd></dl>
<dl> 
<dt><b>-A</b>, <b>--portal_type=</b><i>[ipv4|ipv6]</i></dt> 
<dd>Specify the portal type for the new flash node entry to be created.</dd>
<dd>This option is only valid for <i>flashnode</i> submode of <i>host</i> mode and only with <i>new</i> operation.</dd></dl>
<dl> 
<dt><b>-b</b>, <b>--packetsize=</b><i>packetsize</i><b></b></dt> 
<dd>Specify the ping <i>packetsize</i>.</dd>
<dd>This option is only valid for <i>ping</i> submode.</dd></dl>
<dl> 
<dt><b>-c</b>, <b>--count=</b><i>count</i><b></b></dt> 
<dd><i>count</i> specifies the number of ping iterations.</dd>
<dd>This option is only valid for <i>ping</i> submode.</dd></dl>
<dl> 
<dt><b>-C</b>, <b>--submode=</b><i>op</i><b></b></dt> 
<dd>Specify the submode for mode. <i>op</i> must be name of submode.</dd>
<dd>Currently iscsiadm supports <i>ping</i> as a submode for <i>iface</i>. For example:</dd> 
 
<dd>iscsiadm -m iface -I ifacename -C ping -a ipaddr -b packetsize -c count -i interval</dd> 
 
<dd>For <i>host</i>, it supports <i>chap</i>, <i>flashnode</i> and <i>stats</i> as submodes. For example:</dd> 
 
<dd>iscsiadm -m host -H hostno -C chap -x chap_tbl_idx -o operation</dd> 
 
<dd>iscsiadm -m host -H hostno -C flashnode -x flashnode_idx -o operation</dd> 
 
<dd>iscsiadm -m host -H hostno -C stats</dd></dl>
<dl> 
<dt><b>-d</b>, <b>--debug=</b><i>debug_level</i><b></b></dt> 
<dd>print debugging information. Valid values for <i>debug_level</i> are 0 to 8.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display help text and exit</dd> 
<dt><b>-H</b>, <b>--host=</b><i>[hostno|MAC]</i></dt> 
<dd>The <i>host</i> argument specifies the SCSI host to use for the operation. It can be the scsi host number assigned to the host by the kernel's scsi layer, or the MAC address of a scsi host.</dd> 
<dt><b>-i</b>, <b>--interval=</b><i>interval</i><b></b></dt> 
<dd><i>interval</i> specifies the delay between two ping iterations.</dd>
<dd>This option is only valid for <i>ping</i> submode.</dd></dl>
<dl> 
<dt><b>-I</b>, <b>--interface=</b><i>[iface]</i></dt> 
<dd>The <i>interface</i> argument specifies the iSCSI interface to use for the operation. iSCSI interfaces (<i>iface</i>) are defined in /var/lib/iscsi/ifaces. For hardware iSCSI (e.g. qla4xxx) the <i>iface</i> configuration must have the hardware address (<i>iface.hwaddress</i> = port's MAC address) and the driver/transport_name (<i>iface.transport_name</i>). The <i>iface</i>'s name is then the filename of the iface configuration. For software iSCSI, the iface configuration must have either the hardware address (<i>iface.hwaddress</i>), or the network layer's interface name (<i>iface.net_ifacename</i>), and it must have the driver/transport_name.</dd>
<dd>The available drivers/iscsi_transports are <i>tcp</i> (software iSCSI over TCP/IP), <i>iser</i> (software iSCSI over InfiniBand), <i>qla4xxx</i> (Qlogic 4XXXX and 82XXX HBAs), <i>cxgb3i</i> and <i>cxgb4i</i> (Chelsio T3 and T4 adapters), <i>bnx2i</i> (QLogic Netextreme II adapters), <i>be2iscsi</i> (Emulex 10G adapter), <i>qedi</i> (QLogic QEDI 25/40/100Gb adapter), and <i>ocs</i> (Emulex One Connect storage). Some of these are considered experimental, as they are not fully tested.</dd> 
 
<dd>The <i>hwaddress</i> is the MAC address or for software iSCSI it may be the special value <i>default</i> which directs the initiator to not bind the session to a specific hardware resource and instead allow the network or InfiniBand layer to decide what to do. There is no need to create an iface configuration with the default behavior. If you do not specify an <i>iface</i>, then the default behavior is used.</dd> 
 
<dd>As mentioned above there is a special iface name <i>default</i>. There are others which do not bind the session to a specific card, but instead bind the session to the transport: <i>iser</i>, <i>cxgb3i</i>, <i>cxgb4i</i>, and <i>bnx2i</i>.</dd> 
 
<dd>In <i>discovery</i> mode multiple interfaces can be specified by passing in multiple <i>-I/--interface</i> instances. For example:</dd> 
 
<dd><b>sh#</b> iscsiadm -m discoverydb -t st -p ip:port -I iface0 -I iface2 --discover</dd> 
 
<dd>Will direct iscsiadm to setup the node db to create records which will create sessions through the two interfaces passed in.</dd> 
 
<dd>In <i>node</i> mode, only a single interface is supported in each call to iscsiadm.</dd> 
 
<dd>This option is valid for <i>discovery</i>, <i>node</i> and <i>iface</i> modes.</dd></dl>
<dl> 
<dt><b>-k</b>, <b>--killiscsid=</b><i>[priority]</i></dt> 
<dd>Currently <i>priority</i> must be zero. This will immediately stop all iscsid operations and shutdown iscsid. It does not logout any sessions. Running this command is the same as doing <i>killall iscsid</i>. Neither should normally be used, because if iscsid is doing error recovery or if there is an error while iscsid is not running, the system may not be able to recover. This command and iscsid's SIGTERM handling are experimental.</dd> 
<dt><b>-D</b>, <b>--discover</b></dt> 
<dd>Discover targets using the discovery record with the <i>recid</i> matching the the discovery type and portal passed in. If there is no matching record, it will be created using the iscsid.conf discovery settings. This must be passed in to <i>discoverydb</i> mode to instruct iscsiadm to perform discovery.</dd>
<dd>This option is only valid for <i>SendTargets</i> discovery mode.</dd></dl>
<dl> 
<dt><b>-l</b>, <b>--login</b></dt> 
<dd>For <i>node</i> and <i>fw</i> modes, login to a specified record. For <i>discovery</i> mode, login to all discovered targets.</dd>
<dd>This option is only valid for <i>discovery</i>, <i>node</i>, and <i>fw</i> modes. For <i>fw</i> mode only, <i>name</i> and <i>value</i> pairs can optionally be passed in, so that those values get used for the sessions created. In this case, no <i>op</i> is needed, since <i>update</i> is assumed.</dd></dl>
<dl> 
<dt><b>-L</b>, <b>--loginall=</b><i>[all|manual|automatic|onboot]</i></dt> 
<dd>For <i>node</i> mode, login to all sessions with the node or conn startup values passed in or all running session, except ones marked <i>onboot</i>, if <i>all</i> is passed in.</dd>
<dd>This option is only valid for <i>node</i> mode (it is valid but not functional for <i>session</i> mode).</dd></dl>
<dl> 
<dt><b>-W</b>, <b>---no_wait</b></dt> 
<dd>In <i>node</i>, <i>discovery</i>, or <i>fw</i> (firmware) mode, do not wait for a response from the target(s). This means that success will be returned if the command is able to send the login requests, whether or not they succeed. In this case, it will be up to the caller to poll for success (i.e. session creation).</dd> 
<dt><b>-m</b>, <b>--mode </b><i>op</i></dt> 
<dd>specify the mode. <i>op</i> must be one of <i>discovery</i>, <i>discoverydb</i>, <i>node</i>, <i>fw</i>, <i>host</i>, <i>iface</i> or <i>session</i>.</dd>
<dd>If no other options are specified: for <i>discovery</i>, <i>discoverydb</i> and <i>node</i> mode, all of their respective records are displayed; for <i>session</i> mode, all active sessions and connections are displayed; for <i>fw</i> mode, all boot firmware values are displayed; for <i>host</i> mode, all iSCSI hosts are displayed; and for <i>iface</i> mode, all interfaces setup in /var/lib/iscsi/ifaces are displayed.</dd></dl>
<dl> 
<dt><b>-n</b>, <b>--name=</b><i>name</i></dt> 
<dd>In <i>node</i> mode, specify a field <i>name</i> in a record. In <i>flashnode</i> submode of <i>host</i> mode, specify name of the flash node parameter.</dd>
<dd>For use with the <i>update</i> operator.</dd></dl>
<dl> 
<dt><b>-o</b>, <b>--op=</b><i>op</i></dt> 
<dd>Specifies a database operator <i>op</i>. <i>op</i> must be one of <i>new</i>, <i>delete</i>, <i>update</i>, <i>show</i> or <i>nonpersistent</i>.</dd>
<dd>For <i>iface</i> mode, <i>apply</i> and <i>applyall</i> are also applicable.</dd> 
 
<dd>For <i>flashnode</i> submode of <i>host</i> mode, <i>login</i> and <i>logout</i> are also applicable.</dd> 
 
<dd>This option is valid for all modes except <i>fw</i>. Delete should not be used on a running session. If it is iscsiadm will stop the session and then delete the record.</dd> 
 
<dd>An <i>op</i> of <i>new</i> creates a new database record for a given object. In <i>node</i> mode, the <i>recid</i> is the target name and portal (IP:port). In <i>iface</i> mode, the <i>recid</i> is the iface name. In <i>discovery</i> mode, the <i>recid</i> is the portal and discovery type.</dd> 
 
<dd>In <i>session</i> mode, the <i>new</i> operation logs in a new session using the same node database and iface information as the specified session.</dd> 
 
<dd>In <i>discovery</i> mode, if the <i>recid</i> and <i>new</i> operation is passed in, but the <i>--discover</i> argument is not passed in, then iscsiadm will only create a discovery record (it will not perform discovery). If the <i>--discover</i> argument is passed in with the portal and discovery type, then iscsiadm will create the discovery record if needed, and it will create records for portals returned by the target that do not yet have a node DB record.</dd> 
 
<dd>Setting <i>op</i> to <i>delete</i> deletes the specified <i>recid</i>. In <i>discovery</i> mode, if iscsiadm is performing discovery, it will delete records for portals that are no longer returned.</dd> 
 
<dd>Setting <i>op</i> to <i>update</i> will update the <i>recid</i> with <i>name</i> to the specified <i>value</i>. In discovery mode, if iscsiadm is performing discovery the <i>recid</i>, <i>name</i> and <i>value</i> arguments are not needed. The update operation will operate on the portals returned by the target, and will update the node records with information from the configuration file and command line.</dd> 
 
<dd>The <i>op</i> value of <i>show</i> is the default behaviour for <i>node</i>, <i>discovery</i> and <i>iface</i> mode. It is also used when there are no commands passed into <i>session</i> mode and a running <i>sid</i> is passed in. If <i>name</i> and <i>value</i> are passed in, they are currently ignored in <i>show</i> mode.</dd> 
 
<dd>An <i>op</i> value of <i>nonpersistent</i> instructs iscsiadm to not manipulate the node DB.</dd> 
 
<dd>An <i>op</i> value of <i>apply</i> will cause the network settings to take effect on the specified iface.</dd> 
 
<dd>An <i>op</i> value of <i>applyall</i> will cause the network settings to take effect on all the ifaces whose MAC address or host number matches that of the specific host.</dd> 
 
<dd>An <i>op</i> value of <i>login</i> will log into the specified flash node entry.</dd> 
 
<dd>An <i>op</i> value of <i>logout</i> does the logout from the given flash node entry.</dd></dl>
<dl> 
<dt><b>-p</b>, <b>--portal=</b><i>ip[:port]</i></dt> 
<dd>Use target portal with IP address <i>ip</i> and port <i>port</i>. If <i>port</i><i> is not passed</i> <i>in the default value of 3260 is used.</i></dd>
<dd>IPv6 addresses can be specified as <i>[ddd.ddd.ddd.ddd]:port</i><i> or </i><i>ddd.ddd.ddd.ddd</i>.</dd> 
 
<dd>Hostnames can also be used for the <i>ip</i><i> argument.</i></dd> 
 
<dd>This option is only valid for <i>discovery</i>, or for <i>node</i> operations with the <i>new</i> operator.</dd> 
 
<dd>This should be used along with <i>--target</i> in <i>node</i> mode, to specify what the open-iscsi documents refer to as a node or node record. Note: open-iscsi's use of the word node, does not match the iSCSI RFC's iSCSI Node term.</dd></dl>
<dl> 
<dt><b>-P</b>, <b>--print=</b><i>printlevel</i></dt> 
<dd>If in <i>node</i> mode print nodes in tree format. If in <i>session</i> mode print sessions in tree format. If in <i>discovery</i> mode print the nodes in tree format.</dd> 
<dt><b>-T</b>, <b>--targetname=</b><i>targetname</i></dt> 
<dd>Use target <i>targetname</i>.</dd>
<dd>This should be used along with <i>--portal</i> in <i>node</i> mode, to specify what the open-iscsi documents refer to as a node or node record. Note: open-iscsi's use of the word node, does not match the iSCSI RFC's iSCSI Node term.</dd></dl>
<dl> 
<dt><b>-r</b>, <b>--sid=</b><i>sid | sysfsdir</i></dt> 
<dd>Use session ID <i>sid</i>. The session ID of a session can be found from running iscsiadm in session mode with the <i>--info</i> argument.</dd>
<dd>Instead of a session ID, a sysfs path containing the session can be used. For example using one of the following: /sys/devices/platform/hostH/sessionS/targetH:B:I/H:B:I:L, /sys/devices/platform/hostH/sessionS/targetH:B:I, or /sys/devices/platform/hostH/sessionS, for the <i>sysfsdir</i> argument would result in the session with session ID <i>S</i> to be used.</dd> 
 
<dd><i>sid | sysfsdir</i> is only required for <i>session</i> mode.</dd></dl>
<dl> 
<dt><b>-R</b>, <b>--rescan</b></dt> 
<dd>In <i>session</i> mode, if <i>sid</i> is also passed in, rescan the session. If no <i>sid</i> has been passed in rescan all running sessions.</dd>
<dd>In <i>node</i> mode, rescan a session running through the target, portal, iface tuple passed in.</dd></dl>
<dl> 
<dt><b>-s</b>, <b>--stats</b></dt> 
<dd>Display session statistics. This option when used with <i>host</i> mode, displays host statistics.</dd> 
<dt><b>-S</b>, <b>--show</b></dt> 
<dd>When displaying records, do not hide masked values, such as the CHAP secret (password).</dd>
<dd>This option is only valid for <i>node</i> and <i>session</i> mode.</dd></dl>
<dl> 
<dt><b>-t</b>, <b>--type=</b><i>type</i></dt> 
<dd><i>type</i> must be <i>sendtargets</i> (or abbreviated as <i>st</i>), <i>isns</i> (if enabled), or <i>fw</i>. See the <b>DISCOVERY TYPES</b> section.</dd>
<dd>This option is only valid for <i>discovery</i> mode.</dd></dl>
<dl> 
<dt><b>-u</b>, <b>--logout</b></dt> 
<dd>Logout for the specified record.</dd>
<dd>This option is only valid for <i>node</i> and <i>session</i> mode.</dd></dl>
<dl> 
<dt><b>-U</b>, <b>--logoutall=</b><i>[all,manual,automatic|onboot]</i></dt> 
<dd>Logout of all sessions with the node or conn startup values passed in or all running sessions, except ones marked <i>onboot</i>, if <i>all</i> is passed in.</dd>
<dd>This option is only valid for <i>node</i> mode (it is valid but not functional for <i>session</i> mode).</dd></dl>
<dl> 
<dt><b>-v</b>, <b>--value=</b><i>value</i></dt> 
<dd>Specify a <i>value</i> for use with the <i>update</i> operator, or for firmware login mode.</dd>
<dd>This option is only valid for <i>node</i> mode and <i>flashnode</i> submode of <i>host</i> mode.</dd></dl>
<dl> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version and exit.</dd> 
<dt><b>-x</b>, <b>--index=</b><i>index</i></dt> 
<dd>Specify the <i>index</i> of the entity to operate on.</dd>
<dd>This option is only valid for <i>chap</i> and <i>flashnode</i> submodes of <i>host</i> mode.</dd></dl> <h2>DISCOVERY TYPES</h2>
<p>iSCSI defines 3 discovery types: <i>SendTargets</i>, <i>SLP</i>, and <i>iSNS</i>. <i>SLP</i> is not widely supported, and not supported by this pacakge. SNS supported depends on build options, but is enabled by default.</p>
<p>A special discovery type called <i>fw</i> (for firmware) is also supported, for discovering firmware interfaces, and populating the interface database in the process.</p>
<dl> 
<dt><b>SendTargets</b></dt> 
<dd>A native iSCSI protocol which allows each iSCSI target to send a list of available targets to the initiator.</dd> 
<dt><b>iSNS</b></dt> 
<dd>iSNS (Internet Storage Name Service) records information about storage volumes within a larger network. To utilize iSNS, pass the address and optionally the port of the iSNS server to do discovery to.</dd> 
<dt><b>fw</b></dt> 
<dd>Firmware mode. Several NICs and systems contain a mini iSCSI initiator which can be used for boot. To get the values used for boot the <i>fw</i> option can be used. Doing <i>fw</i> discovery does not store persistent records in the node or discovery DB, because the values are stored in the system's or NIC's resource.</dd>
<dd>Performing <i>fw</i> discovery will print the portals, like with other discovery methods. To see other settings like CHAP values and initiator settings, like you would in <i>node</i> mode, run <i>iscsiadm -m fw</i>.</dd></dl> <h2>EXIT STATUS</h2>
<p>On success 0 is returned. On error one of the return codes below will be returned.</p>
<p>Commands that operate on multiple objects (sessions, records, etc), iscsiadm/iscsistart will return the first error that is encountered. iscsiadm/iscsistart will attempt to execute the operation on the objects it can. If no objects are found ISCSI_ERR_NO_OBJS_FOUND is returned.</p>
<dl> 
<dt><b>0</b></dt> 
<dd>ISCSI_SUCCESS - command executed successfully.</dd> 
<dt><b>1</b></dt> 
<dd>ISCSI_ERR - generic error code.</dd> 
<dt><b>2</b></dt> 
<dd>ISCSI_ERR_SESS_NOT_FOUND - session could not be found.</dd> 
<dt><b>3</b></dt> 
<dd>ISCSI_ERR_NOMEM - could not allocate resource for operation.</dd> 
<dt><b>4</b></dt> 
<dd>ISCSI_ERR_TRANS - connect problem caused operation to fail.</dd> 
<dt><b>5</b></dt> 
<dd>ISCSI_ERR_LOGIN - generic iSCSI login failure.</dd> 
<dt><b>6</b></dt> 
<dd>ISCSI_ERR_IDBM - error accessing/managing iSCSI DB.</dd> 
<dt><b>7</b></dt> 
<dd>ISCSI_ERR_INVAL - invalid argument.</dd> 
<dt><b>8</b></dt> 
<dd>ISCSI_ERR_TRANS_TIMEOUT - connection timer expired while trying to connect.</dd> 
<dt><b>9</b></dt> 
<dd>ISCSI_ERR_INTERNAL - generic internal iscsid/kernel failure.</dd> 
<dt><b>10</b></dt> 
<dd>ISCSI_ERR_LOGOUT - iSCSI logout failed.</dd> 
<dt><b>11</b></dt> 
<dd>ISCSI_ERR_PDU_TIMEOUT - iSCSI PDU timed out.</dd> 
<dt><b>12</b></dt> 
<dd>ISCSI_ERR_TRANS_NOT_FOUND - iSCSI transport module not loaded in kernel or iscsid.</dd> 
<dt><b>13</b></dt> 
<dd>ISCSI_ERR_ACCESS - did not have proper OS permissions to access iscsid or execute iscsiadm command.</dd> 
<dt><b>14</b></dt> 
<dd>ISCSI_ERR_TRANS_CAPS - transport module did not support operation.</dd> 
<dt><b>15</b></dt> 
<dd>ISCSI_ERR_SESS_EXISTS - session is logged in.</dd> 
<dt><b>16</b></dt> 
<dd>ISCSI_ERR_INVALID_MGMT_REQ - invalid IPC MGMT request.</dd> 
<dt><b>17</b></dt> 
<dd>ISCSI_ERR_ISNS_UNAVAILABLE - iSNS service is not supported.</dd> 
<dt><b>18</b></dt> 
<dd>ISCSI_ERR_ISCSID_COMM_ERR - a read/write to iscsid failed.</dd> 
<dt><b>19</b></dt> 
<dd>ISCSI_ERR_FATAL_LOGIN - fatal iSCSI login error.</dd> 
<dt><b>20</b></dt> 
<dd>ISCSI_ERR_ISCSID_NOTCONN - could not connect to iscsid.</dd> 
<dt><b>21</b></dt> 
<dd>ISCSI_ERR_NO_OBJS_FOUND - no records/targets/sessions/portals found to execute operation on.</dd> 
<dt><b>22</b></dt> 
<dd>ISCSI_ERR_SYSFS_LOOKUP - could not lookup object in sysfs.</dd> 
<dt><b>23</b></dt> 
<dd>ISCSI_ERR_HOST_NOT_FOUND - could not lookup host.</dd> 
<dt><b>24</b></dt> 
<dd>ISCSI_ERR_LOGIN_AUTH_FAILED - login failed due to authorization failure.</dd> 
<dt><b>25</b></dt> 
<dd>ISCSI_ERR_ISNS_QUERY - iSNS query failure.</dd> 
<dt><b>26</b></dt> 
<dd>ISCSI_ERR_ISNS_REG_FAILED - iSNS registration/deregistration failed.</dd> 
<dt><b>27</b></dt> 
<dd>ISCSI_ERR_OP_NOT_SUPP - operation not support</dd> 
<dt><b>28</b></dt> 
<dd>ISCSI_ERR_BUSY - device or resource in use</dd> 
<dt><b>29</b></dt> 
<dd>ISCSI_ERR_AGAIN - operation failed, but retrying later may succeed</dd> 
<dt><b>30</b></dt> 
<dd>ISCSI_ERR_UNKNOWN_DISCOVERY_TYPE - unknown discovery type</dd> 
<dt><b>31</b></dt> 
<dd>ISCSI_ERR_CHILD_TERMINATED - child process terminated</dd> 
<dt><b>32</b></dt> 
<dd>ISCSI_ERR_SESSION_NOT_CONNECTED - session likely not connected</dd>
</dl> <h2>EXAMPLES</h2>
<p>Discover targets at a given IP address:</p>
<dl> 
 
<dd><b>sh#</b> iscsiadm --mode discoverydb --type sendtargets --portal 192.168.1.10 --discover</dd>
</dl>
<p>Login, must use a node record id found by the discovery:</p>
<dl> 
 
<dd><b>sh#</b> iscsiadm --mode node --targetname iqn.2001-05.com.doe:test --portal 192.168.1.1:3260 --login</dd>
</dl>
<p>Logout:</p>
<dl> 
 
<dd><b>sh#</b> iscsiadm --mode node --targetname iqn.2001-05.com.doe:test --portal 192.168.1.1:3260 --logout</dd>
</dl>
<p>List node records:</p>
<dl> 
 
<dd><b>sh#</b> iscsiadm --mode node</dd>
</dl>
<p>Display all data for a given node record:</p>
<dl> 
 
<dd><b>sh#</b> iscsiadm --mode node --targetname iqn.2001-05.com.doe:test --portal 192.168.1.1:3260</dd>
</dl>
<p>List all sessions:</p>
<dl> 
 
<dd><b>sh#</b> iscsiadm --mode session</dd>
</dl>
<p>List all sessions in tree format:</p>
<dl> 
 
<dd><b>sh#</b> iscsiadm --mode session --print</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/iscsi/iscsid.conf</dt> 
<dd>The configuration file read by <b>iscsid</b> and <b>iscsiadm</b> on startup.</dd> 
<dt>/etc/iscsi/initiatorname.iscsi</dt> 
<dd>The file containing the iSCSI InitiatorName and InitiatorAlias read by <b>iscsid</b> and <b>iscsiadm</b> on startup.</dd> 
<dt>/var/lib/iscsi/nodes/</dt> 
<dd>This directory contains the nodes with their targets.</dd> 
<dt>/var/lib/iscsi/send_targets</dt> 
<dd>This directory contains the portals.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-iscsid/">iscsid</a></b>(8)</p> <h2>AUTHORS</h2>
<p>Open-iSCSI project &lt;http://www.open-iscsi.com/&gt; <br/> Alex Aizman &lt;itn780@yahoo.com&gt; <br/> Dmitry Yusupov &lt;dmitry_yus@yahoo.com&gt;</p>
