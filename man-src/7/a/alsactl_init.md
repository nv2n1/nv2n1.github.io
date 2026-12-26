---
title: "alsactl_init(7)"
name: "alsactl_init"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alsactl_init/"
description: "alsactl_init – alsa control management - initialization"
---

<p>alsactl_init – alsa control management - initialization</p> <h2>DESCRIPTION</h2>
<p>&quot;alsactl init&quot; provides soundcard specific initialization.</p> <h2>CONFIGURATION</h2>
<p>All &quot;alsactl init&quot; configuration files are placed in /usr/share/alsa/init/ directory. The top level configuration file is /usr/share/alsa/init/00main. The default top-level file can be also specified using -i or --initfile parameter for the alsactl tool. Every file consists of a set of lines of text. All empty lines or lines beginning with '#' will be ignored.</p> <h3>Rules files</h3>
<p>The &quot;alsactl init&quot; rules are read from the files located in the /usr/share/alsa/init/*. The top level configuration file is /usr/share/alsa/init/00main. Every line in the rules file contains at least one key value pair. There are two kind of keys, match and assignment keys. If all match keys are matching against its value, the rule gets applied and the assign keys get the specified value assigned.</p>
<p>A rule may consists of a list of one or more key value pairs separated by a comma. Each key has a distinct operation, depending on the used operator. Valid operators are:</p>
<p><b>==</b></p>
<p>Compare for equality.</p>
<p><b>!=</b></p>
<p>Compare for non-equality.</p>
<p><b>=</b></p>
<p>Assign a value to a key. Keys that represent a list, are reset and only this single value is assigned.</p>
<p><b>+=</b></p>
<p>Add the value to a key that holds a list of entries.</p>
<p><b>:=</b></p>
<p>Assign a value to a key finally; disallow any later changes, which may be used to prevent changes by any later rules.</p>
<p>The following key names can be used to match against device properties:</p>
<p><b>CARDINDEX</b></p>
<p>Match the card index of the ALSA driver.</p>
<p><b>CTL{</b><b></b><i>attribute</i><b>}</b></p>
<p>Set or test universal control attribute. Possible attributes:</p><p><b>numid</b></p>
<p>Numeric control identification.</p>
<p><b>iface</b>, <b>interface</b></p>
<p>Control interface name (CARD, HWEDEP, MIXER, PCM, RAWMIDI, TIMER, SEQUENCER)</p>
<p><b>subdev</b>, <b>subdevice</b></p>
<p>Subdevice number.</p>
<p><b>name</b></p>
<p>Control name</p>
<p><b>index</b></p>
<p>Control index</p>
<p><b>type</b></p>
<p>Control type (BOOLEAN, INTEGER, INTEGER64, ENUMERATED, BYTES, IEC958)</p>
<p><b>attr</b>, <b>attribute</b></p>
<p>Attributes (stored in a string - use match characters * and ?):</p><p><b>r</b></p>
<p>control is readable</p>
<p><b>w</b></p>
<p>control is writable</p>
<p><b>v</b></p>
<p>control is volatile</p>
<p><b>i</b></p>
<p>control is inactive</p>
<p><b>l</b></p>
<p>control is locked</p>
<p><b>R</b></p>
<p>control is TLV readable</p>
<p><b>W</b></p>
<p>control is TLV writable</p>
<p><b>C</b></p>
<p>control is TLV commandable</p>
<p><b>o</b></p>
<p>process is owner of this control</p>
<p><b>u</b></p>
<p>control created in user space</p> <p><b>owner</b></p>
<p>Control owner process PID number</p>
<p><b>count</b></p>
<p>Control count of values</p>
<p><b>min</b></p>
<p>Value range - minimum value</p>
<p><b>max</b></p>
<p>Value range - maximum value</p>
<p><b>step</b></p>
<p>Value range - step value</p>
<p><b>dBmin</b></p>
<p>Value range - minimum dB value</p>
<p><b>dBmax</b></p>
<p>Value range - maximum dB value</p>
<p><b>items</b></p>
<p>Enumerated value - number of text items</p>
<p><b>enums</b></p>
<p>Enumerated value - list of text names stored between '|' character</p>
<p><b>value</b></p>
<p>Value of control stored to a string delimited by comma (,).</p>
<p><b>do_search</b></p>
<p>Search for a control. Value &quot;1&quot; is returned if a control was found. The CTL{name} key might contain match characters * and ?. An control index might be specified as first argument starting from zero (e.g. CTL{do_search 2}=&quot;1&quot;).</p>
<p><b>do_count</b></p>
<p>Search for a controls and return total count of matched ones. The CTL{name} key might contain match characters * and ?.</p> <p><b>CONFIG{sysfs_device}</b></p>
<p>The relative path to sysfs subsystem specifying the root directory of a soundcard device. Usually, it should be set to &quot;/class/sound/card$cardinfo{card}/device&quot;.</p>
<p><b>ATTR{</b><b></b><i>filename</i><b>}</b></p>
<p>Match sysfs attribute values of the soundcard device. The relative path to sysfs tree must be defined by CONFIG{sysfs_device} key. Trailing whitespace in the attribute values is ignored, if the specified match value does not contain trailing whitespace itself. Depending on the type of operator, this key is also used to set the value of a sysfs attribute.</p>
<p><b>ENV{</b><b></b><i>key</i><b>}</b></p>
<p>Match against the value of an environment variable. Up to five <b>ENV</b> keys can be specified per rule. Depending on the type of operator, this key is also used to export a variable to the environment.</p>
<p><b>PROGRAM</b></p>
<p>Execute external program. The key is true, if the program returns without exit code zero. The whole event environment is available to the executed program. The program's output printed to stdout is available for the RESULT key.</p><p>Several buildin commands are available:</p>
<p><b>__ctl_search</b></p>
<p>Search for a control. The CTL{name} key might contain match characters * and ?. An control index might be specified as first argument starting from zero (e.g. PROGRAM=&quot;__ctl_search 2&quot;).</p>
<p><b>__ctl_count</b></p>
<p>Search for a controls and return total count of matched ones. The CTL{name} key might contain match characters * and ?.</p> <p><b>RESULT</b></p>
<p>Match the returned string of the last PROGRAM call. This key can be used in the same or in any later rule after a PROGRAM call.</p>
<p>Most of the fields support a shell style pattern matching. The following pattern characters are supported:</p>
<p><b>*</b></p>
<p>Matches zero, or any number of characters.</p>
<p><b>?</b></p>
<p>Matches any single character.</p>
<p><b>[]</b></p>
<p>Matches any single character specified within the brackets. For example, the pattern string 'tty[SR]' would match either 'ttyS' or 'ttyR'. Ranges are also supported within this match with the '-' character. For example, to match on the range of all digits, the pattern [0-9] would be used. If the first character following the '[' is a '!', any characters not enclosed are matched.</p>
<p>The following keys can get values assigned:</p>
<p><b>CTL{numid}</b>, <b>CTL{iface}</b>, <b>CTL{device}</b>, <b>CTL{subdev}</b>, <b>CTL{name}</b>, <b>CTL{index}</b>,</p>
<p>Select universal control element.</p>
<p><b>CTL{value}</b></p>
<p>Value is set (written) also to soundcard's control device and RESULT key is set to errno code. The result of set operation is always true (it means continue with next key on line).</p>
<p><b>CTL{values}</b></p>
<p>Value is set (written) also to soundcard's control device (all control values are set to specified value) and RESULT key is set to errno code. The result of set operation is always true (it means continue with next key on line).</p>
<p><b>CTL{write}</b></p>
<p>Value is set (written) also to soundcard's control device (all control values are set to specified value). The result of set operation is true when operation succeed (it means continue with next key on line).</p>
<p><b>ENV{</b><b></b><i>key</i><b>}</b></p>
<p>Export a variable to the environment. Depending on the type of operator, this key is also to match against an environment variable.</p>
<p><b>RESULT</b></p>
<p>Set RESULT variable. Note that PROGRAM also sets this variable, but setting this variable manually might be useful to change code execution order (included files).</p>
<p><b>LABEL</b></p>
<p>Named label where a GOTO can jump to.</p>
<p><b>GOTO</b></p>
<p>Jumps to the next LABEL with a matching name. The goto cannot jump backward.</p>
<p><b>INCLUDE</b></p>
<p>Include the specified filename or files in specified directory.</p><p>When a directory is specified, only the files with the extension &quot;.conf&quot; are read. Also they are read in the alphabetical order. Thus it's highly recommended to use some number prefix (e.g. &quot;01-something.conf&quot;) to assure the order of execucions.</p> <p><b>ACCESS</b></p>
<p>Check if specified file or directory exists</p>
<p><b>CONFIG{sysfs_device}</b></p>
<p>The relative path to sysfs subsystem specifying the root directory of a soundcard device. Usually, it should be set to &quot;/class/sound/card$cardinfo{card}/device&quot;.</p>
<p><b>PRINT</b></p>
<p>PRINT value to stdout.</p>
<p><b>ERROR</b></p>
<p>PRINT value to stderr.</p>
<p><b>EXIT</b></p>
<p>Exit immediately and set program exit code to value (should be integer). If value is &quot;return&quot; string, parser leaves current included file and returns to parent configuration file.</p>
<p>The <b>PROGRAM</b>, <b>RESULT</b>, <b>CTL{value}</b>, <b>PRINT</b>, <b>ERROR</b>, <b>EXIT</b>, <b>CONFIG{}</b> fields support simple printf-like string substitutions. It allows the use of the complete environment set by earlier matching rules. For all other fields, substitutions are applied while the individual rule is being processed. The available substitutions are:</p>
<p><b>$cardinfo{</b><b></b><i>attribute</i><b>}</b>, <b>%i{</b><b></b><i>attribute</i><b>}</b></p>
<p>See CARDINFO{} for more details.</p>
<p><b>$ctl{</b><b></b><i>attribute</i><b>}</b>, <b>%C{</b><b></b><i>attribute</i><b>}</b></p>
<p>See CTL{} for more details.</p>
<p><b>$attr{</b><b></b><i>file</i><b>}</b>, <b>%s{</b><b></b><i>file</i><b>}</b></p>
<p>The value of a sysfs attribute found at the device, where all keys of the rule have matched. If the attribute is a symlink, the last element of the symlink target is returned as the value.</p>
<p><b>$env{</b><b></b><i>key</i><b>}</b>, <b>%E{</b><b></b><i>key</i><b>}</b></p>
<p>The value of an environment variable.</p>
<p><b>$result</b>, <b>%c</b></p>
<p>The string returned by the external program requested with PROGRAM. A single part of the string, separated by a space character may be selected by specifying the part number as an attribute: <b>%c{N}</b>. If the number is followed by the '+' char this part plus all remaining parts of the result string are substituted: <b>%c{N+}</b></p>
<p><b>$sysfsroot</b>, <b>%r</b></p>
<p>Root directory where sysfs file-system is mounted. Ususally, this value is just &quot;/sys&quot;.</p>
<p><b>$config{</b><b></b><i>key</i><b>}</b>, <b>%g{</b><b></b><i>key</i><b>}</b></p>
<p>The value of a configuration variable. See CONFIG{} for more details.</p>
<p><b>%%</b></p>
<p>The '%' character itself.</p>
<p><b>$$</b></p>
<p>The '$' character itself.</p>
<p>The count of characters to be substituted may be limited by specifying the format length value. For example, '%3s{file}' will only insert the first three characters of the sysfs attribute</p> <h2>AUTHOR</h2>
<p>Written by Jaroslav Kysela &lt;perex@perex.cz&gt;</p>
<p>Some portions are written by Greg Kroah-Hartman &lt;greg@kroah.com&gt; and Kay Sievers &lt;kay.sievers@vrfy.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-alsactl/">alsactl</a></b>(1)</p>
