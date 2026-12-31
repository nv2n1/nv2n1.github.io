---
title: "amanda-changers(7)"
name: "amanda-changers"
section: "7"
letter: "a"
url: "/docs/linux/man/7-amanda-changers/"
description: "amanda-changers – Configuring and Using Amanda Changers"
---

<p>amanda-changers – Configuring and Using Amanda Changers</p> <h2>DESCRIPTION</h2>
<p>Amanda uses changers to arbitrate access to devices (<b><a href="/docs/linux/man/7-amanda-devices/">amanda-devices</a></b>(7)) and data volumes. Changers provide an abstraction of tape robots, but are used to manage non-tape media, too. Amanda communicates with changers through the Changer API. This manpage contains a <i>user-level</i> overview of the API, and does not address details that are only of concern to developers. For that purpose, consult the Amanda source code and http://wiki.zmanda.com.</p> <h2>TRANSITION</h2>
<p>The Amanda Changer API version 1.0 is no longer supported.</p>
<p>The Amanda Changer API version 2.0, composed of perl objects that can manage parallel access to multiple devices and other complexity. At this point, all Amanda programs use the new Changer API directly.</p>
<p>The Changer API strives to treat all changers identically, so that Amanda's behavior is independent of the changer in use. However, some parts of Amanda operate differently depending on whether a changer can efficiently search for a volume with a given label. This distinction is really only apparent with tape libraries: those with barcode readers can quickly find a desired tape, while those without may fall back to an inefficient scan of each volume. The capability to perform quick searches is called &quot;fast-search&quot;, and each changer is annotated below to indicate its support.</p> <h2>SPECIFYING CHANGERS</h2>
<p>Changer specifications are strings like chg-disk:/my/vtapes. The chg- prefix serves to differentiate changers from devices (see <b><a href="/docs/linux/man/7-amanda-devices/">amanda-devices</a></b>(7)). The next portion (disk, in this case) identifies the particular changer driver to use, and everything that follows the : is interpreted by the driver. Note that the : character is required, even when nothing follows it.</p>
<p>A name which does not match this pattern, is treated as an Amanda device, and is wrapped by the single-device changer, e.g., chg-single:tape:/dev/rmt/0.</p>
<p>Changers which require additional parameters can also be described in <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5) with &quot;changer&quot; sections. Such a changer defininition creates a changer &quot;alias&quot;, in this case named <i>hp-robot</i>, which can then be named where an application expects a changer - for example, the target of the <b>amvault</b> command or in a global <b>tpchanger</b> parameter.</p> <h3>CONFIGURATION</h3>
<p>The preferred method of specifying configuration for a changer is as a &quot;changer&quot; section in <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5). The <i>tapedev</i> parameter then indicates, by name, the changer that will be used by default by most Amanda programs. For example:</p>

<pre>define changer hp-robot {
    tapedev &quot;chg-robot:/dev/sg1&quot;
    property &quot;tape-device&quot; &quot;0=tape:/dev/nst0&quot;
    property append &quot;tape-device&quot; &quot;1=tape:/dev/nst1&quot;
    device-property &quot;BLOCK_SIZE&quot; &quot;512k&quot;
}
# ...
tapedev &quot;hp-robot&quot;</pre>
<p>Several changer drivers accept <i>changer properties</i> which control the behavior of the changer. These properties must be specified in a changer definition, as in the <i>hp-robot</i> example, above.</p>
<p>Devices, too, can take properties to control their behavior (see <b><a href="/docs/linux/man/7-amanda-devices/">amanda-devices</a></b>(7)). Device properties can come from four places: implicit device properties (from tapetype parameters), global device properties (from global <i>device-property</i> parameters), properties in device definitions, and properties in changer definitions. Properties are applied in this order, with later properties taking priority.</p>
<p>There are only three implicit properties: <i>MAX_VOLUME_USAGE</i> is set based on the tapetype <i>length</i> parameter, <i>READ_BLOCK_SIZE</i> is set if <i>readblocksize</i> is set, and <i>BLOCK_SIZE</i> is set based on the <i>blocksize</i> parameter.</p>
<p>Global device properties always apply. If the changer specifies a device by alias, then device properties from the definition apply. If the changer is specified by an alias, then properties from that definition applied.</p> <h2>CHANGER DRIVERS</h2>
<p>This section lists the changer drivers included with Amanda, and basic instructions for using them. For complete How-To information, consult the Amanda wiki at http://wiki.zmanda.com.</p> <h3>chg-aggregate:changer</h3>
<pre>define changer robot0 {
  tpchanger &quot;chg-robot:/dev/sg0&quot;
  property &quot;tape-device&quot; &quot;0=tape:/dev/rmt/0&quot; &quot;1=tape:/dev/rmt/1&quot;
}
define changer robot1 {
  tpchanger &quot;chg-robot:/dev/sg1&quot;
  property &quot;tape-device&quot; &quot;0=tape:/dev/rmt/2&quot; &quot;1=tape:/dev/rmt/3&quot;
}
define changer single {
  tpchanger &quot;chg-single:/dev/rmt/4&quot;
}
define changer aggregate {
  tpchanger &quot;chg-aggregate:{robot0,robot1,single}&quot;
  property &quot;state-filename&quot; &quot;/etc/amanda/CONF/aggregate.state&quot;
}
tpchanger &quot;aggregate&quot;</pre>
<p>This changer driver allow the use of two or more changers or standalone drives in sequence.</p> <h3>Properties</h3>
<p>LOCK-TIMEOUT</p> <p>The time in seconds amanda wait to lock the statefile (default:1000)</p> <p>STATE_FILENAME</p> <p>The name of the state file (default: &quot;$CONFIG_DIR/$changer_name.state&quot;.</p> <h3>chg-disk:VTAPEROOT</h3>
<pre>tpchanger &quot;chg-disk:/var/mnt/vtapes&quot;
property &quot;num-slot&quot; &quot;10&quot;
property &quot;auto-create-slot&quot; &quot;yes&quot;
property &quot;removable&quot; &quot;yes&quot;
property &quot;mount&quot; &quot;yes&quot;
property &quot;umount&quot; &quot;yes&quot;
property &quot;umount-lockfile&quot; &quot;/etc/amanda/conf/vtapes-lock&quot;
property &quot;umount-idle&quot; &quot;1&quot;</pre>
<p>This changer driver replaces the old <b>chg-disk</b>, supporting parallel access to vtapes stored in directories named slotN in the directory specified after chg-disk:. It does so by creating numbered &quot;drives&quot; so that simultaneous processes can access distinct slots. This changer is fast-search capable.</p>
<p>The current slot can be accessed using the device name file:VTAPEROOT. This is useful for the <b><a href="/docs/linux/man/8-amrestore/">amrestore</a></b>(8) command line.</p> <h3>Properties</h3>
<p>AUTO-CREATE-SLOT</p> <p>If a slotN directory in the range 1 to NUM-SLOT does not already exist, and this property is true, then the changer will create the directory.</p> <p>LOCK-TIMEOUT</p> <p>The time in seconds amanda wait to lock the statefile (default:1000)</p> <p>MOUNT</p> <p>If this property is true, the changer try to mount the removable disk if nothing is mounted. The system must be configured to allow the amanda user to mount it.</p> <p>NUM-SLOT</p> <p>The minimum number of slots in the changer, where the first slot is slot1. If additional slot directories exist, they will also be used.</p> <p>REMOVABLE</p> <p>If this property is true, then the changer will verify that the changer directory (e.g., /var/mnt/vtapes) is on a different filesystem from its parent directory (e.g., /var/mnt). This is useful for removable disks, as it will prevent Amanda from creating slot directories when the removable disk is not mounted.</p> <p>UMOUNT</p> <p>If this property is true, the changer try to umount the removable disk when it exit. The system must be configured to allow the amanda user to umount it.</p> <p>UMOUNT-LOCKFILE</p> <p>If UMOUNT is set, it require a lockfile outside of the mount point to prevent race.</p> <p>UMOUNT-IDLE</p> <p>If set, the changer try to umount the removable disk when it is not in use. The umount-idle value is a delay in second to wait before doing the umount. A value &gt;= 1 is required to prevent useless mount/umount.</p> <h3>chg-diskflat:VTAPEROOT</h3>
<pre>tpchanger &quot;chg-diskflat:/var/mnt/vtapes-flat&quot;
property &quot;num-slot&quot; &quot;10&quot;
property &quot;auto-create-slot&quot; &quot;yes&quot;
property &quot;removable&quot; &quot;yes&quot;
property &quot;mount&quot; &quot;yes&quot;
property &quot;umount&quot; &quot;yes&quot;
property &quot;umount-lockfile&quot; &quot;/etc/amanda/conf/vtapes-flat-lock&quot;
property &quot;umount-idle&quot; &quot;1&quot;</pre>
<p>This changer driver can be used only with the diskflat device, supporting parallel access to vtapes stored in files named with the label in the directory specified after chg-diskflat:. It does so by creating numbered &quot;drives&quot; so that simultaneous processes can access distinct slots. This changer is fast-search capable.</p> <h3>Properties</h3>
<p>Have the same properties as the chg-disk changers</p> <h3>chg-multi:DEVICE-LIST</h3>
<pre>tpchanger &quot;chg-multi:{/dev/nst0,/dev/nst1,/dev/nst2}&quot;
changerfile &quot;chg-multi-state&quot;</pre>
<p>This script simply round-robins a number of distinct device names, as specified in the <i>tpchanger</i> setting. It is useful when all volumes for a configuration have different device names -- for example, if you have many standalone drive. The <i>changerfile</i> must exist; it is used to save the state file.</p>
<p>The child devices are specified using the same syntax as for the RAIT device (see <b><a href="/docs/linux/man/7-amanda-changers/">amanda-changers</a></b>(7)). The range specification can be especially useful here:</p>

<pre>tpchanger &quot;chg-multi:s3:mycompany-backups/tape-{001..100}&quot;</pre>
<p>This changer is not fast-search capable.</p> <h3>Properties</h3>
<p>FIRST-SLOT</p> <p>This property gives the number of the first slot. The default value is &quot;1&quot;.</p> <p>LOCK-TIMEOUT</p> <p>The time in seconds amanda wait to lock the statefile (default:1000)</p> <h3>Special Operations</h3>
<p>A number of special operations are available for <b>chg-multi</b> via <b><a href="/docs/linux/man/8-amtape/">amtape</a></b>(8) subcommands.</p>
<p>The <b>reset</b> subcommand will change the current slot to the first available slot, but does not erase any stored state maintained by the changer.</p>
<p>The <b>eject</b> subcommand will eject the volume in the given drive</p>
<p>The <b>clean</b> subcommand is not yet implemented.</p>
<p>The <b>update</b> subcommand instructs the changer to update its state database. Given no arguments, the changer will scan all available slots, loading each tape and reading its label. Especially for large libraries, this can take a long time. If only a few slots have changed, they can be listed on the command line:</p>

<pre>amtape CONFIG update 1-3,9</pre><p>In this case, the changer will only scan the stated slots. Finally, the changer will not scan at all if it is given the tape label for the slot:</p>
<pre>amtape CONFIG update 2=DailySet-028</pre><p>In this case, the changer updates its state to indicate that DailySet-028 is in slot 2, without trying to load the tape.</p>
<pre>amtape CONFIG update 1-3,9=</pre><p>In this case, the changer marks the stated slots as an unknown state.</p>
<pre>amtape CONFIG update error=</pre><p>In this case, the changer marks all slot in error as an unknown state.</p><h3>chg-rait:{CHILD1,CHILD2,..}</h3>
<pre>define changer vtape {
    tpchanger &quot;chg-disk:/path/to/vtape&quot;
}
define changer robot {
    tpchanger &quot;chg-robot:/dev/sg0&quot;
    tapedev &quot;tape:/dev/nst0&quot;
}
tpchanger &quot;chg-rait:{vtape,robot}&quot;</pre>
<p>This changer script constructs RAIT devices out of the devices provided by several &quot;sub-changers&quot;. The sub-changers are specified using the same shell-like syntax as the RAIT device (see <b><a href="/docs/linux/man/7-amanda-devices/">amanda-devices</a></b>(7)).</p>
<p>Chg-rait does not require that all of the child changers have the same slot names: compound slot names are created by combining the slot names supplied by the child changers using the same shell-like syntax. For example, if the child changers return slots &quot;top&quot;, &quot;strange&quot;, and &quot;3&quot;, then the RAIT changer will return &quot;{top,strange,3}&quot;. This makes it possible to, for example, mirror data on tapes in slots 1-10 to tapes in slots 11-20 of the same robot, using two <b>chg-zd-mtx</b> child changers (and, naturally, two tape drives). In this arrangement, the first slot would be named {1,11}.</p>
<p>As a convenience to the user, the RAIT changer will also accept un-braced slot names, and supply the same name to each child changer. Thus with a 4-device RAIT changer, &quot;17&quot; is equivalent to &quot;{17,17,17,17}&quot;.</p>
<p>Drive names are parsed in a similar fashion, for operations that take drive names (clean and eject).</p>
<p>This changer is fast-search capable only if all of its child changers are fast-search capable.</p> <h3>chg-null:</h3>
<pre>tpchanger &quot;chg-null:&quot;</pre>
<p>This changer always provides the device &quot;null:&quot;. It is sometimes useful in conjunction with <b>chg-rait:</b>.</p> <h3>chg-robot:DEVICE</h3>
<pre>define changer robot {
    tpchanger &quot;chg-robot:/dev/sg0&quot;
    property &quot;tape-device&quot; &quot;0=tape:/dev/rmt/0&quot; &quot;1=tape:/dev/rmt/1&quot;
    property &quot;eject-before-unload&quot; &quot;yes&quot;
    property &quot;use-slots&quot; &quot;1-5,11-20&quot;
}
tpchanger &quot;robot&quot;</pre>
<p>This changer drives a robotic tape library using the operating system's <b>mtx</b> command. It replaces the ancient <b>chg-zd-mtx</b> script. The changer uses all of the information available to operate as efficiently as possible. Even without a barcode reader, the changer can usually load a tape immediately, without resorting to a sequential scan of many tapes. It is capable of sharing state across multiple Amanda configurations, avoiding conflicts and optimally tracking the contents of the library.</p>
<p>This changer does not accept a <b>changerdev</b> parameter, but the <b>changerfile</b> parameter can be used to specify a filename at which it should store its state. Ordinarily, this state is stored in a file named after the changer device under <i>$localstatedir/amanda</i>, e.g., <b>/var/amanda/chg-robot-dev-sg0</b>. There should be a single such statefile for each distinct tape library attached to the Amanda server, even if multiple Amanda configurations reference that library.</p>
<p>With a barcode reader present, it is possible for <b>chg-robot</b> to track the state of the library reliably, even recognizing tapes that are removed and later re-inserted (by remembering their barcodes). Without barcodes, the changer can still remember the slot in which it last saw the tape with a particular label, although this information can become stale if the tapes are rearranged by an operator. In any case, the changer will never &quot;hunt&quot; for a tape by repeatedly loading slots and checking labels. If the changer's state is inaccurate, use the <b><a href="/docs/linux/man/8-amtape/">amtape</a></b>(8) subcommand <b>update</b>.</p>
<p>This changer is fast-search capable even without a barcode reader. For such libraries, it is the responsibility of the operator to <b>update</b> the changer when tapes are added to or removed from the library.</p>
<p>There is a shell script in the contrib/ directory of Amanda's source distribution which can help you convert a <b>chg-zd-mtx</b> configuration into a <b>chg-robot</b> configuration. Just give it your Amanda configuration name:</p>

<pre>  sh contrib/convert-zd-mtx-to-robot.sh $config</pre><p>The script can be downloaded at http://github.com/zmanda/amanda/raw/master/contrib/convert-zd-mtx-to-robot.sh</p><h3>Special Operations</h3>
<p>A number of special operations are available for <b>chg-robot</b> via <b><a href="/docs/linux/man/8-amtape/">amtape</a></b>(8) subcommands.</p>
<p>The <b>reset</b> subcommand will change the current slot to the first available slot, but does not erase any stored state maintained by the changer.</p>
<p>The <b>eject</b> subcommand will unload the volume in the given drive, ejecting first if the changer properties dictate. Note that, despite the subcommand name, the changer attempts to avoid the state where a volume has been ejected from the drive but not unloaded back to a storage slot.</p>
<p>The <b>clean</b> subcommand is not yet implemented.</p>
<p>The <b>update</b> subcommand instructs the changer to update its state database. Given no arguments, the changer will scan all available slots, loading each tape and reading its label. Especially for large libraries, this can take a long time. If only a few slots have changed, they can be listed on the command line:</p>

<pre>amtape CONFIG update 1-3,9</pre><p>In this case, the changer will only scan the stated slots. Finally, the changer will not scan at all if it is given the tape label for the slot:</p>
<pre>amtape CONFIG update 2=DailySet-028</pre><p>In this case, the changer updates its state to indicate that DailySet-028 is in slot 2, without trying to load the tape.</p>
<pre>amtape CONFIG update 1-3,9=</pre><p>In this case, the changer marks the stated slots as an unknown state.</p>
<pre>amtape CONFIG update error=</pre><p>In this case, the changer marks all slot in error as an unknown state.</p><h3>Properties</h3>
<p>BROKEN-DRIVE-LOADED-SLOT</p> <p>Set this boolean property to true if mtx doesn't return correctly which slot is loaded in a drive.</p> <p>DRIVE-CHOICE</p> <p>This property controls the algorithm used to select a drive in which to load a tape. If set to the default (&quot;lru&quot;), the changer attempts to use the least recently used drive, resulting in a round-robin behavior. The &quot;firstavail&quot; algorithm selects the first available drive, thus preferring the first drive specified via the TAPE-DEVICE property.</p> <p>EJECT-BEFORE-UNLOAD</p> <p>Set this boolean property to true if the library requires an <b>offline</b> operation be performed on the tape drive before it can be unloaded. If set, then <b>mt</b> will be invoked to perform this operation. Most libraries do not require this workaround.</p> <p>EJECT-DELAY</p> <p>This is the time between ejecting a tape and unloading the volume to a storage slot, and defaults to 0 seconds. It is only used if EJECT-BEFORE-UNLOAD is true. See &quot;Timing&quot;, below.</p> <p>FAST-SEARCH</p> <p>This boolean property indicates whether the changer advertises the ability to find volumes without sequential scanning. The traditional taperscan algorithm alters its behavior based on this flag, so it is sometimes necessary to adjust it, although the changer will always search for a desired tape using the most efficient means available. The default value is true.</p> <p>IGNORE-BARCODES</p> <p>If this boolean property is true, then chg-robot will ignore any barcode information that the library provides. This property is probably only useful when the library returns incorrect barcodes, for example due to a malfunction in the barcode reader.</p> <p>LOAD-POLL</p>
<p>This property specifies the timing of Amanda's polling for the tape drive to be ready after loading a new tape. See &quot;Timing&quot;, below.</p><p>The script &quot;polls&quot; by trying to open the tape device repeatedly until no error is encountered. The property specifies the time to wait before the first poll (D), the frequency at which to poll and retry on errors (P); and the time after which it should give up (U). The format is</p>

<pre>&quot;D [poll P [until U]]&quot;</pre><p>For a simple delay with no polling, use e.g.,</p>
<pre>property &quot;load-poll&quot; &quot;13s&quot;</pre><p>To delay and then poll, use e.g.,</p>
<pre>property &quot;load-poll&quot; &quot;13s poll 5s&quot;</pre><p>and to add a maximum total time, use e.g.,</p>
<pre>property &quot;load-poll&quot; &quot;0s poll 5s until 2m&quot;</pre><p>The default value is <b>&quot;0s poll 3s until 2m&quot;</b>.</p>
<p>LOCK-TIMEOUT</p> <p>The time in seconds amanda wait to lock the statefile (default:1000)</p> <p>MTX</p> <p>The path to the 'mtx' binary. The default value is defined at compile time.</p> <p>STATUS-INTERVAL</p> <p>This is the minimum time between invocations of <b>mtx status</b> to determine the state of the changer library. The default value, 2 seconds, avoids back-to-back status invocations but ensures that the metadata is up to date. For operating systems or libraries where the <b>mtx</b> <b>status</b> takes a considerable time to complete, this value should be increased. See &quot;Timing&quot;, below.</p> <p>TAPE-DEVICE</p> <p>This property describes the correspondence of drive numbers in the library to Amanda devices, in the format <i>DRIVE=DEVICE</i>. The property can be specified multiple times to describe multiple devices. The device will usually be a tape device name starting with <b>tape:</b>, but may also refer to a device alias (see <b><a href="/docs/linux/man/7-amanda-devices/">amanda-devices</a></b>(7)). As a shortcut, if the <b>tapedev</b> parameter is specified in the changer definition, then it is assumed to be the device name for drive 0.</p> <p>UNLOAD-DELAY</p> <p>This specifies the minimum time between an unload operation any any subsequent operation. The default value is 0 seconds. See &quot;Timing&quot;, below.</p> <p>USE-SLOTS</p> <p>This property, if specifies, enumerates the slots to which this changer should limit itself. The slots are specified as a comma-separated list of ranges, e.g., &quot;1-5,11-15,19,22&quot;. The property can be specified more than once, and the resulting sets will be combined. The changer will refuse to load tapes not found in these slots, except for import/export purposes.</p> <h3>Timing</h3>
<p>Tape libraries are fickle, and in many cases will report that an operation is complete when it is still in progress. Chg-robot takes several timing-related properties to accommodate such behavior.</p>
<p>A typical sequence of operations performed during a load are: get library status, eject a tape, unload the tape back to a storage slot, load a new tape, and read the label on that tape to ensure the drive is ready.</p>
<p>On most systems, the library status check is nearly instantaneous -- the changer library provides its cached state to the host without initiating any robot motion. In order to keep its metadata up-to-date, chg-robot runs this command very frequently, but this frequency can be reduced (at the cost of potentially stale metadata) by setting the STATUS-INTERVAL property to a larger value.</p>
<p>Some tape libraries do not integrate the eject operation (performed by the embedded tape drive) with the unload operation (performed by the library robot), and can actually cause physical damage by attempting to remove the tape before the ejection is complete. For such changers, set the EJECT-DELAY property to allow enough time for the eject to complete.</p>
<p>Once a tape is unloaded, if the library needs time to &quot;quiesce&quot; before processing another command, add that time to the UNLOAD-DELAY parameter. No other operations will be performed on the library until this delay has elapsed.</p>
<p>Once a tape has been loaded, chg-robot waits until the drive is ready before allowing Amanda to use the volume, as described for LOAD-POLL, above.</p>
<p>Each of the times specified in these properties may be given as integers with the optional suffix <b>s</b> for seconds (the default) or <b>m</b> for minutes.</p> <h3>chg-ndmp:HOST[:PORT]@SCSIDEV</h3>
<pre>    tpchanger &quot;chg-ndmp:filer.company.com@/dev/sg0&quot;
    property        &quot;tape-device&quot; &quot;0=ndmp:filer.company.com@/dev/rtape0&quot;
    property append &quot;tape-device&quot; &quot;1=ndmp:filer.company.com@/dev/rtape1&quot;
    property &quot;use-slots&quot; &quot;1-12&quot;
    property &quot;ndmp-auth&quot; &quot;text&quot;
    property &quot;ndmp-username&quot; &quot;luke&quot;
    property &quot;ndmp-password&quot; &quot;leia&quot;</pre>
<p>This changer is very similar to <b>chg-robot</b>, but controls a tape changer on an NDMP server instead of a local device. The <b>HOST</b> in the <b>tpchanger</b> should be the hostname of the NDMP server. The <b>PORT</b> is optional. The <b>SCSIDEV</b> should specify the SCSI device on the NDMP server which controls the changer. The format of this parameter is implementation-specific.</p>
<p>The appropriate authentication properties will be automatically set on any devices created by this changer.</p> <h3>Properties</h3>
<p>This changer supports all of the properties supported by <b>chg-robot</b>, although the value of <b>MTX</b> is ignored. The following properties are also recognized:</p>
<p>NDMP_AUTH</p> <p>Authentication method to use to connect to the NDMP server. One of &quot;md5&quot; (default), &quot;text&quot;, &quot;none&quot; (for an empty authentication attempt) or &quot;void&quot; (for no authentication attempt at all).</p> <p>NDMP-PASSWORD</p> <p>The password for the NDMP server.</p> <p>NDMP-USERNAME</p> <p>The username for the NDMP server.</p> <p>VERBOSE</p> <p>If true, enables the NDMJOB library's verbose (packet-level) debugging.</p> <h3>chg-single:DEVICE</h3>
<pre>tpchanger &quot;chg-single:tape:/dev/nst0&quot;</pre>
<p>This changer is for use with standalone drive, it can work with any device. The device (<b>tape:/dev/nst0</b>) must be set in the tpchanger definition.</p>
<p>The <b>chg-single</b> changer has no property.</p> <h3>Unmaintained Changers</h3>
<p>Amanda has many other changer scripts and programs beyond those described here (see the changer-src/ in the source directory), but most of these scripts are unmaintained and undocumented, and will be removed when the new changer API is fully implemented.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5), <b><a href="/docs/linux/man/7-amanda-devices/">amanda-devices</a></b>(7)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHOR</h2>
<p><b>Dustin J. Mitchell</b> &lt;dustin@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
