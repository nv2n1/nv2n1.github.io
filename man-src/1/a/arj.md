---

title: "arj(1)"
name: "arj"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arj/"
description: "arj – Archiver for .arj files"
---

<p>arj – Archiver for .arj files</p> <h2>SYNOPSIS</h2>
<pre><code>arj command [-switch[-|+|option]] archive[.arj] [base directory] [!list name|path name|wildcard name]</code></pre><h2>DESCRIPTION</h2>
<p><i>arj</i> is a compression and file archiving utility. It was invented by Robert K. Jung. <i>ARJ</i> stands for <i>A</i>rchived by <i>R</i>obert <i>J</i>ung.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>ac</b></dt> 
<dd>Add Chapter to chapter archive.</dd> 
<dt><b>cc</b></dt> 
<dd>Convert archive to Chapter archive.</dd> 
<dt><b>dc</b></dt> 
<dd>Delete last Chapter from archive.</dd> 
<dt><b>a</b></dt> 
<dd>Add files to archive.</dd> 
<dt><b>b</b></dt> 
<dd>execute Batch or dos command.</dd> 
<dt><b>c</b></dt> 
<dd>Comment archive files.</dd> 
<dt><b>d</b></dt> 
<dd>Delete files from archive.</dd> 
<dt><b>e</b></dt> 
<dd>Extract files from archive.</dd> 
<dt><b>f</b></dt> 
<dd>Freshen files in archive.</dd> 
<dt><b>g</b></dt> 
<dd>Garble files in archive.</dd> 
<dt><b>i</b></dt> 
<dd>check Integrity of the <b>arj</b> program.</dd> 
<dt><b>j</b></dt> 
<dd>Join archives to archive</dd> 
<dt><b>k</b></dt> 
<dd>remove obsolete bacKup files.</dd> 
<dt><b>l</b></dt> 
<dd>List contents of archive.</dd> 
<dt><b>m</b></dt> 
<dd>Move files to archive.</dd> 
<dt><b>n</b></dt> 
<dd>reName files in archive.</dd> 
<dt><b>o</b></dt> 
<dd>Order files in archive.</dd> 
<dt><b>p</b></dt> 
<dd>Print files to standard output.</dd> 
<dt><b>q</b></dt> 
<dd>recover damaged <b>arj</b> file.</dd> 
<dt><b>r</b></dt> 
<dd>Remove paths from filenames.</dd> 
<dt><b>s</b></dt> 
<dd>Sample files to screen with pause.</dd> 
<dt><b>t</b></dt> 
<dd>Test integrity of archive.</dd> 
<dt><b>u</b></dt> 
<dd>Update files to archive.</dd> 
<dt><b>v</b></dt> 
<dd>Verbosely list contents of archive.</dd> 
<dt><b>w</b></dt> 
<dd>Where are text strings in archive.</dd> 
<dt><b>x</b></dt> 
<dd>eXtract files with full pathname.</dd> 
<dt><b>y</b></dt> 
<dd>copY archive with new options.</dd>
</dl> <h2>SWITCHES</h2>
<dl> 
<dt><b>c</b></dt> 
<dd>skip time-stamp Check</dd> 
<dt><b>e</b></dt> 
<dd>Exclude paths from names</dd> 
<dt><b>f</b></dt> 
<dd>Freshen existing files</dd> 
<dt><b>g</b></dt> 
<dd>Garble with password</dd> 
<dt><b>i</b></dt> 
<dd>with no progress Indicator</dd> 
<dt><b>m</b></dt> 
<dd>with Method 0, 1, 2, 3, 4</dd> 
<dt><b>n</b></dt> 
<dd>only New files (not exist)</dd> 
<dt><b>r</b></dt> 
<dd>Recurse subdirectories</dd> 
<dt><b>u</b></dt> 
<dd>Update files (new and newer)</dd> 
<dt><b>v</b></dt> 
<dd>enable multiple Volumes</dd> 
<dt><b>w</b></dt> 
<dd>assign Work directory</dd> 
<dt><b>x</b></dt> 
<dd>eXclude selected files</dd> 
<dt><b>y</b></dt> 
<dd>assume Yes on all queries</dd> 
<dt><b>hk</b></dt> 
<dd>enable ARJ-PROTECT damage protection</dd>
</dl> <h2>DETAILED SWITCHES</h2>
<dl> 
<dt><b>-</b></dt> 
<dd>Disables switch char</dd> 
<dt><b>+</b></dt> 
<dd>Inhibits ARJ_SW usage</dd>
</dl>
<p>+var: set environment variable</p>
<dl> 
<dt><b>@</b></dt> 
<dd>Set 1 token per response file line</dd> 
<dt><b>!</b></dt> 
<dd>Set list char (!)</dd> 
<dt><b>&amp;</b></dt> 
<dd>Set batch critical error handler</dd> 
<dt><b>#</b></dt> 
<dd>Select files by number</dd> 
<dt><b>$</b></dt> 
<dd>Add/extract volume label</dd>
</dl>
<p>$A: add/extract label to drive A</p>
<dl> 
<dt><b>a</b></dt> 
<dd>Allow any file Attribute</dd>
</dl>
<p>a1: any files, directories and UNIX special files</p>
<dl> 
<dt><b>b</b></dt> 
<dd>Backup changed files</dd>
</dl> <pre>b1: Backup changed, reset archive bits
b2: only reset archive bits
b3: reset archive bit during restore
b4: do not restore bits, reset arc
b5: do not restore any file attributes</pre> 
<dl> 
<dt><b>c</b></dt> 
<dd>Skip time-stamp Check</dd> 
<dt><b>d</b></dt> 
<dd>Delete added files asks permission before deleting</dd>
</dl> <pre>d1: Delete without permission (same as <b>arj m</b>)
d2: Truncate instead of deleting</pre> 
<dl> 
<dt><b>e</b></dt> 
<dd>Exclude paths from names</dd>
</dl>
<p>e1: Exclude base dir from names</p>
<dl> 
<dt><b>f</b></dt> 
<dd>Freshen existing files</dd>
</dl> <pre>f1: Freshen with OLDER files
f2: Freshen with DIFFERENT files
f3: Freshen with CRC mismatched files</pre> 
<dl> 
<dt><b>g</b></dt> 
<dd>Garble with password</dd>
</dl> <pre>g<i>stew</i>: garble with password stew
g?: prompt for password</pre> 
<dl> 
<dt><b>i</b></dt> 
<dd>Show no progress Indicator</dd>
</dl> <pre>i1: show bar graph Indicator
i2: show percentage and bar graph
i3: total progress percentage
i4: total progress bar graph
i5: total percentage and bar graph
i6: total percentage and file graph</pre> 
<dl> 
<dt><b>k</b></dt> 
<dd>Keep a .bak of <b>arj</b> archive</dd> 
<dt><b>l</b></dt> 
<dd>Create List_name file</dd>
</dl>
<p>l<i>names.list</i>: create <i>names.list</i></p>
<dl> 
<dt><b>m</b></dt> 
<dd>With Method 0, 1, 2, 3, 4</dd>
</dl> <pre>m0: store (no compression)
m1: good compression (default)
m2: less memory and compression
m3: FAST! less compression
m4: FASTEST! least compression</pre> 
<dl> 
<dt><b>n</b></dt> 
<dd>Only New files (not exist)</dd> 
<dt><b>o</b></dt> 
<dd>On or after YYYYMMDDHHMMSS</dd>
</dl> <pre>o:       on today
o19901225: on/after 12/25/1990
ob: Before YYYYMMDDHHMMSS
ob:       before today
ob19901225: before 12/25/1990
od: no older than N Days
od5: five or less days old
oa: After YYYYMMDDHHMMSS (last access)
oa:       on today
oa19901225: after 12/25/1990
oab: Before YYYYMMDDHHMMSS (last access)
oab:      before today
oab19901225: before 12/25/1990
oc: After YYYYMMDDHHMMSS (created)
oc:       on today
oc19901225: after 12/25/1990
ocb: Before YYYYMMDDHHMMSS
ocb:      before today
ocb19901225: before 12/25/1990</pre> 
<dl> 
<dt><b>p</b></dt> 
<dd>Match using full Pathnames</dd>
</dl>
<p>p1: match Pathname with subdirs</p>
<dl> 
<dt><b>q</b></dt> 
<dd>Query on each file</dd> 
<dt><b>r</b></dt> 
<dd>Recurse subdirectories</dd> 
<dt><b>s</b></dt> 
<dd>Set archive time-Stamp to newest</dd>
</dl> <pre>s1: save original time-Stamp
s2: set archive time-Stamp
s3: save both original time-Stamps</pre> 
<dl> 
<dt><b>t</b></dt> 
<dd>Set file Type (default 0)</dd>
</dl> <pre>t0: set binary file type
t1: set C text file type
t1f: force C text file type
t1g: set C text with graphics</pre> 
<dl> 
<dt><b>u</b></dt> 
<dd>Update files (new + newer)</dd>
</dl> <pre>u1: Update files (new + OLDER)
u2: Update files (new + different)
u3: Update files (new + CRC mismatch)</pre> 
<dl> 
<dt><b>v</b></dt> 
<dd>Enable multiple Volumes</dd>
</dl> <pre>v360: build 362000 byte volumes
v50K: build 50000 byte volumes
va: auto-detect space available
vd<i>/tmp/*</i>: delete <i>/tmp/*</i>
ve: use alternate volume naming
vi: inhibit diskette change test
vr50K: reserve 50000 bytes of space on first volume
vs: provide command prompt
vs<b>cmd</b>: execute <b>cmd</b> before each vol
vv: beep between volumes
vw: keep Whole files in volumes
vz: provide command with no echo
v360,v720,v1200,v1440: abbrevs Volume options may be in any order
       except s and z which must be last</pre> 
<dl> 
<dt><b>w</b></dt> 
<dd>Assign Work directory</dd>
</dl>
<p>w<i>/tmp</i>: use <i>/tmp</i> as work directory</p>
<dl> 
<dt><b>x</b></dt> 
<dd>eXclude selected files</dd>
</dl> <pre>x<i>*.sh</i>: exclude <i>*.sh</i> files
x!<i>names</i>: exclude files in <i>names</i> multiple exclusions are allowed</pre> 
<dl> 
<dt><b>y</b></dt> 
<dd>Assume Yes on all queries except diskette volume prompts <br/> Use this switch for batch mode</dd> 
<dt><b>z</b></dt> 
<dd>Supply archive comment file <b>_</b> Convert filenames to lower case</dd>
</dl> <pre>z<i>arc.cmt</i>: use <i>arc.cmt</i> for comments
z<i>/dev/null</i>: use to strip comments</pre>  <h2>SHIFTED SWITCHES</h2>
<dl> 
<dt><b>h#</b></dt> 
<dd>Append date string to name</dd>
</dl> <pre>h#1: append time string to name
h#2: append DHHMMSS to name (custom: h#{Y,M,D,N,h,m,s})
h#YYYY-MMDD: append YYYY-MMDD</pre> 
<dl> 
<dt><b>h$</b></dt> 
<dd>Try to use longnames (Win2000)</dd> 
<dt><b>h2</b></dt> 
<dd>Obsolete synonym for -2 group of options</dd> 
<dt><b>ha</b></dt> 
<dd>Ignore readonly Attribute</dd> 
<dt><b>hb</b></dt> 
<dd>Select by file attribute/type</dd>
</dl> <pre>a - archive bit set
b - archive bit clear
r - readonly
s - system
h - hidden
d - directory
n - normal file, not d,h,r,s,c,l
c - chapter label
l - volume label
f - abbrev for n,d,r,s,h
u - UNIX special files
w - win95 long filenames
hb: select all types
hbsh: select hidden, system only
hbd: select dirs only</pre> 
<dl> 
<dt><b>hc</b></dt> 
<dd>Execute Command at <b>arj</b> start</dd>
</dl>
<p>hc<b>clear</b>: execute <b>clear</b></p>
<dl> 
<dt><b>he</b></dt> 
<dd>Skip test of security Envelope</dd>
</dl>
<p>he1: set error on security Envelope</p>
<dl> 
<dt><b>hf</b></dt> 
<dd>Set short filenames only</dd>
</dl> <pre>hf1: set longnames in file comment or extract with <i>w95lname.nnn</i>
hf2: use long filenames in DOS
hf3: set longnames in file comment using shortname wildcards
hf4: set all files archived in Windows as Windows long filenames</pre> 
<dl> 
<dt><b>hg</b></dt> 
<dd>Specify garble module filename</dd>
</dl> <pre>hg<i>arjcrypt.so</i>: set <i>arjcrypt.so</i> as name of garble module
hg!: specify use of 40 bit encryption</pre> 
<dl> 
<dt><b>hi</b></dt> 
<dd>Detailed display in Index files</dd> 
<dt><b>hk</b></dt> 
<dd>Build data protection record</dd> 
<dt><b>hk</b></dt> 
<dd>Default amount of recovery data</dd>
</dl> <pre>hk1: more recovery data
hk9: maximum amount of recovery data
     Disable ARJ-PROTECT when used with the <b>&quot;y&quot;</b> command</pre> 
<dl> 
<dt><b>hl</b></dt> 
<dd>Return error for Listfile error</dd> 
<dt><b>hm</b></dt> 
<dd>Increase file list capacity</dd>
</dl> <pre>hm!: redirect -hm temp file
hm! : move temp file to XMS mem
hm!<i>/tmp</i> : move temp file to <i>/tmp</i></pre> 
<dl> 
<dt><b>hn</b></dt> 
<dd>Specify non-existent filespec</dd>
</dl>
<p>hn<b>####</b>: set <b>####</b> as filespec</p>
<dl> 
<dt><b>ho</b></dt> 
<dd>Only extract files with matches</dd>
</dl>
<p>ho1: Only extract files without matches</p>
<dl> 
<dt><b>hq</b></dt> 
<dd>Ignore open access error on adds</dd>
</dl> <pre>hq1: ignore open not found error on adds
hq2: ignore access and not found on adds</pre> 
<dl> 
<dt><b>hr</b></dt> 
<dd>Try to ignore archive errors</dd> 
<dt><b>hs</b></dt> 
<dd>Disable file Sharing</dd> 
<dt><b>ht</b></dt> 
<dd>Set Target directory</dd>
</dl>
<p>ht<i>/destdir</i></p>
<dl> 
<dt><b>hu</b></dt> 
<dd>Allow Update of volume archives</dd> 
<dt><b>hv</b></dt> 
<dd>Check for <b>arj</b> version</dd> 
<dt><b>hw</b></dt> 
<dd>Scroll save search filename display</dd>
</dl>
<p>hw1: display only filenames with matches</p>
<dl> 
<dt><b>hx</b></dt> 
<dd>Set default archive extensions</dd>
</dl>
<p>hx<i>.arj.sdn</i></p>
<dl> 
<dt><b>hy</b></dt> 
<dd>set <b>arj32</b> to use ANSI codepage set <b>arj</b> to extract ANSI codepage archive</dd>
</dl> <pre>hy1: force <b>arj32</b> to use OEM codepage
hy2: force <b>arj32</b> to use ANSI codepage</pre> 
<dl> 
<dt><b>hz</b></dt> 
<dd>Create an ARJ-SECURITY envelope</dd> 
<dt><b>j#</b></dt> 
<dd>Store only CRC and not the file</dd>
</dl> <pre>j#1: store only date, size, attributes
j#2: restore file attributes
j#3: restore file dates
j#4: restore file attributes and dates</pre> 
<dl> 
<dt><b>j$</b></dt> 
<dd>Do not process file DTA and DTC</dd> 
<dt><b>ja</b></dt> 
<dd>Set P command to display ANSI</dd>
</dl>
<p>ja1: inhibit the display of comments</p>
<dl> 
<dt><b>jb</b></dt> 
<dd>Set chapter backup processing</dd>
</dl> <pre>jb0: clear chapter archive status
jb*: select all chapter backup files</pre> 
<dl> 
<dt><b>jc</b></dt> 
<dd>Exit after Count of files</dd>
</dl> <pre>jc5: exit after 5 files
jc <i>nam1 nam2</i>: exit after 2 files</pre> 
<dl> 
<dt><b>jd</b></dt> 
<dd>Ensure free Disk space</dd>
</dl> <pre>e -jd<i>50K</i>: skip file if&lt;<i>50000</i> free
l -jd<i>1000</i>: set error if&lt;<i>1000</i> free</pre> 
<dl> 
<dt><b>je</b></dt> 
<dd>Create self-extracting archive</dd>
</dl>
<p>je1: create SFXJR archive</p>
<dl> 
<dt><b>jf</b></dt> 
<dd>Store/use Full specified path</dd>
</dl>
<p>jf1: store/use path minus drive</p>
<dl> 
<dt><b>jg</b></dt> 
<dd>[OBSOLETE]</dd>
</dl>
<p>jg1: [OBSOLETE]</p>
<dl> 
<dt><b>jh</b></dt> 
<dd>Set Huffman buffer size</dd>
</dl> <pre>jh<i>65535</i>: set to <i>65535</i> bytes (max)
jh<i>2048</i>: set to <i>2048</i> bytes (min)</pre> 
<dl> 
<dt><b>ji</b></dt> 
<dd>Create Index file</dd>
</dl>
<p>ji<i>index.file</i>: create <i>index.file</i></p>
<dl> 
<dt><b>jk</b></dt> 
<dd>Keep temp archive on error</dd> 
<dt><b>jl</b></dt> 
<dd>Display only filespecs</dd> 
<dt><b>jm</b></dt> 
<dd>Set Maximum compression mode</dd>
</dl>
<p>jm1: set faster Maximum compression</p>
<dl> 
<dt><b>jn</b></dt> 
<dd>Restart volumes at fileName</dd>
</dl> <pre>jn<i>/bin/test</i>: restart at <i>/bin/test</i>
jn: get restart information from previously written index file</pre> 
<dl> 
<dt><b>jo</b></dt> 
<dd>Query when updating archive file</dd>
</dl> <pre>jo: extract to unique Output names
jo1: extract to unique Output names keeping file extension</pre> 
<dl> 
<dt><b>jp</b></dt> 
<dd>Pause after each screenful</dd>
</dl>
<p>jp<i>50</i>: pause, set page size to <i>50</i></p>
<dl> 
<dt><b>jq</b></dt> 
<dd>Set string parameter</dd>
</dl>
<p>jq<i>string</i>: set parameter to <i>string</i></p>
<dl> 
<dt><b>jr</b></dt> 
<dd>Recover broken archive files</dd>
</dl>
<p>jr1: Recover badly broken archive files</p>
<dl> 
<dt><b>js</b></dt> 
<dd>Store archives by suffix (default is arj, arc, lzh, pak, rar, zip, zoo, j, and uc2).</dd>
</dl>
<p>js<i>.zoo</i>: store only <i>.zoo</i> files</p>
<dl> 
<dt><b>jt</b></dt> 
<dd>Test temporary archive by CRC</dd>
</dl> <pre>jt1: Test CRC and file contents
jt2: Test only added file contents
jt3: Test only file date-time and size</pre> 
<dl> 
<dt><b>ju</b></dt> 
<dd>Translate UNIX style paths</dd> 
<dt><b>jv</b></dt> 
<dd>Set Verbose display</dd>
</dl>
<p>jv1: set special verbose list mode</p>
<dl> 
<dt><b>jw</b></dt> 
<dd>Set extract output filename</dd>
</dl>
<p>jw<i>new.file</i>: output to <i>new.file</i></p>
<dl> 
<dt><b>jx</b></dt> 
<dd>Start at eXtended position</dd>
</dl>
<p>jx<i>10000</i>: start at position 10000</p>
<dl> 
<dt><b>jy</b></dt> 
<dd>Suppress queries assuming Yes</dd>
</dl> <pre>a - skip append query
c - skip create directory query
d - skip delete files query
k - skip disk space available query
n - skip new filename prompt
o - skip overwrite file query
r - erase all type-ahead before query
s - skip scanned enough text query
v - skip proceed to next volume query
y - accept single character Y/N/A/Q
jycny: skip create, new name queries in single character
        input mode</pre> 
<dl> 
<dt><b>jz</b></dt> 
<dd>Supply file for file comment</dd>
</dl> <pre>jz<i>file.cmt</i>: use <i>file.cmt</i> for comments
jz<i>/dev/null</i>: use to strip file comments</pre> 
<dl> 
<dt><b>2a</b></dt> 
<dd>Serialize names on extraction</dd> 
<dt><b>2b</b></dt> 
<dd>[UNIX] restrict to Block devices</dd>
</dl> <pre>2b or 2b<i>.</i>: current device only
2b-<i>/usr</i>: all except where <i>/usr</i> is located</pre> 
<dl> 
<dt><b>2c</b></dt> 
<dd>[OS/2, NT] handle Crit. EAs only</dd> 
<dt><b>2d</b></dt> 
<dd><b>arj</b>/DOS compatibility mode</dd>
</dl>
<p>2d1: (OBSOLETE) comment compatibility</p>
<dl> 
<dt><b>2e</b></dt> 
<dd>[OS/2, NT] filter Extended attrs</dd>
</dl> <pre>2e.*: pack/unpack system EAs only
2e.ICON?: pack/unpack icons only
2e: disable EAs handling</pre> 
<dl> 
<dt><b>2f</b></dt> 
<dd>Disable comment serialization across multiple volumes</dd> 
<dt><b>2h</b></dt> 
<dd>[UNIX] Disable hardlink handling</dd>
</dl>
<p>2h1: Extract hardlinks as symlinks</p>
<dl> 
<dt><b>2k</b></dt> 
<dd>Skip century display in dates</dd>
</dl>
<p>2k1: use a non-ambiguous date display format</p>
<dl> 
<dt><b>2l</b></dt> 
<dd>[OS/2, NT] treat .LONGNAME EAs as filenames when possible</dd> 
<dt><b>2o</b></dt> 
<dd>[UNIX] store/restore file ownership</dd>
</dl>
<p>2o1: Store numeric UID/GID values 2o2: Same as -2o but saves group as well</p>
<dl> 
<dt><b>2p</b></dt> 
<dd>Specify process Priority class</dd>
</dl> <pre>OS/2, NT: 2p1...2p4
Linux, FreeBSD: 2p1...2p41</pre> 
<dl> 
<dt><b>2r</b></dt> 
<dd>Revert directory Recursion order</dd> 
<dt><b>2s</b></dt> 
<dd>[UNIX] preserve Symlink properties</dd> 
<dt><b>2x</b></dt> 
<dd>[OS/2, NT]: eXclude extended attrs</dd>
</dl>
<p>2x.ICON?: ignore icons</p> <h2>DEFAULTS</h2>
<pre>Save path information in archive
Save long filenames
Save/restore extended attributes
Save/restore file date-time created and accessed in Win95 and OS/2
Save timestamps in the UNIX format under UNIX-like operating systems
Don't save drive and root in path information
Display comment ANSI sequences with built-in display handler
Prompt before overwriting output files
Use method 1 compression
Use binary mode
Use ! as list file symbol
The <b>&quot;ac&quot;</b> command is an abbreviation for <b>&quot;u -u2 -jb&quot;</b>
The <b>&quot;cc&quot;</b> command is an abbreviation for <b>&quot;y -jb&quot;</b>
The <b>&quot;dc&quot;</b> command is an abbreviation for <b>&quot;d -jb&quot;</b></pre>
<p>Under Win32, <b>arj</b> uses OEM codepage by default. The <b>&quot;-hy&quot;</b> option sets <b>arj</b> to use the ANSI codepage which is the Windows graphical environment default. <b>arj</b>/Win32 self-extracting archives should be built using the <b>&quot;-hy&quot;</b> option.</p>
<p>To ensure compatibility with previous versions of <b>arj</b>, the <b>&quot;-2d&quot;</b> parameter has to be specified when archiving under UNIX.</p> <h2>USER PROMPT RESPONSES</h2>
<dl> 
<dt><b>Yes</b></dt> 
<dd>yes</dd> 
<dt><b>No</b></dt> 
<dd>no</dd> 
<dt><b>Quit</b></dt> 
<dd>abort out of <b>arj</b></dd> 
<dt><b>Always</b></dt> 
<dd>always assume yes for current type of query</dd> 
<dt><b>Skip</b></dt> 
<dd>always assume no for current type of query</dd> 
<dt><b>Global</b></dt> 
<dd>always assume yes for all queries except diskette volume prompts</dd> 
<dt><b>Command</b></dt> 
<dd>prompt for and execute one system command</dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>ARJ_SW</b> = <b>-jyry -jv -i1</b> <br/> <b>ARJ_SW</b> = <i>/etc/arj.cfg</i></p> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Success</dd> 
<dt><b>1</b></dt> 
<dd>Warning (specified file to add to archive not found, specified file to list, extract, etc., not found, or answering negatively to &quot;OK to proceed to next volume...&quot; prompt)</dd> 
<dt><b>2</b></dt> 
<dd>Fatal error</dd> 
<dt><b>3</b></dt> 
<dd>CRC error (header or file CRC error or bad password)</dd> 
<dt><b>4</b></dt> 
<dd>ARJ-SECURITY error or attempt to update an ARJ-SECURED archive</dd> 
<dt><b>5</b></dt> 
<dd>Disk full or write error</dd> 
<dt><b>6</b></dt> 
<dd>Cannot open archive or file</dd> 
<dt><b>7</b></dt> 
<dd>Simple user error (bad parameters)</dd> 
<dt><b>8</b></dt> 
<dd>Not enough memory</dd> 
<dt><b>9</b></dt> 
<dd>Not an <b>arj</b> archive</dd> 
<dt><b>10</b></dt> 
<dd>[DOS] XMS memory error (read or write)</dd> 
<dt><b>11</b></dt> 
<dd>User control break</dd> 
<dt><b>12</b></dt> 
<dd>Too many chapters (over 250)</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Add files minus directory structure:</dt> 
<dd><b>arj</b> a -e archive *</dd> 
<dt>Add two files to archive:</dt> 
<dd><b>arj</b> a archive <i>name1 name2</i></dd> 
<dt>Add files to archive with verification:</dt> 
<dd><b>arj</b> a -jt archive *</dd> 
<dt>Add files with maximum compression:</dt> 
<dd><b>arj</b> a -jm archive *</dd> 
<dt>Add several directories of files:</dt> 
<dd><b>arj</b> a archive ... <i>dir1 dir2 dir3</i></dd> 
<dt>Add thousands of files to an archive:</dt> 
<dd><b>arj</b> a -hm1 -r archive *</dd> 
<dt>Add a chapter to an archive:</dt> 
<dd><b>arj</b> ac archive <i>/foo/dir/*</i> -r</dd> 
<dt>Comment archive header only:</dt> 
<dd><b>arj</b> c archive -z<i>cmt.fil</i></dd> 
<dt>Convert standard archive to chapter:</dt> 
<dd><b>arj</b> cc archive</dd> 
<dt>Convert chapter archive to standard:</dt> 
<dd><b>arj</b> y archive -jb0</dd> 
<dt>Delete the last chapter from an archive:</dt> 
<dd><b>arj</b> dc archive *</dd> 
<dt>Strip archive comment only:</dt> 
<dd><b>arj</b> c archive -z<i>/dev/null</i></dd> 
<dt>Extract files from archive:</dt> 
<dd><b>arj</b> e archive</dd> 
<dt>Extract maintaining directory structure:</dt> 
<dd><b>arj</b> x archive</dd> 
<dt>Extract new and newer files without query:</dt> 
<dd><b>arj</b> e archive -u -y</dd> 
<dt>Extract subdirectory from archive:</dt> 
<dd><b>arj</b> e archive <i>subdir/*</i> -p1</dd> 
<dt>Extract files to directory:</dt> 
<dd><b>arj</b> x archive <i>destdir/</i> *</dd> 
<dt>Extract files to directory:</dt> 
<dd><b>arj</b> x archive * -htdestdir</dd> 
<dt>Extract files to directory with space:</dt> 
<dd><b>arj</b> x archive &quot;<i>Some Dir/ </i>&quot;</dd> 
<dt>Extract files to directory with space:</dt> 
<dd><b>arj</b> x archive &quot;-ht<i>Some Dir</i>&quot;</dd> 
<dt>Extract a Win95 archive to plain DOS:</dt> 
<dd><b>arj</b> x archive -hf2</dd> 
<dt>List files in archive:</dt> 
<dd><b>arj</b> l archive</dd> 
<dt>Move files to archive:</dt> 
<dd><b>arj</b> m archive <i>*.tex</i></dd> 
<dt>Move files from archive:</dt> 
<dd><b>arj</b> e -d archive <i>*.tex</i></dd> 
<dt>Recover files from a damaged archive:</dt> 
<dd><b>arj</b> x archive -jr</dd> 
<dt>Test integrity of files in archive:</dt> 
<dd><b>arj</b> t archive</dd> 
<dt>Test multiple <b>arj</b> archives:</dt> 
<dd><b>arj</b> t <i>*.arj</i> -hr</dd> 
<dt>Add files to a multiple volume archive:</dt> 
<dd><b>arj</b> a -va <i>/floppy/archive</i> *</dd> 
<dt>Create up to 999 archive volumes:</dt> 
<dd><b>arj</b> a -va <i>/floppy/archive.001</i></dd> 
<dt>Extract from a multiple volume archive:</dt> 
<dd><b>arj</b> x -v <i>/floppy/archive</i></dd> 
<dt>Create a multiple volume self-extractor:</dt> 
<dd><b>arj</b> a -va -je <i>/floppy/archive</i> *</dd> 
<dt>Convert archive to self-extractor:</dt> 
<dd><b>arj</b> y -je1 archive</dd> 
<dt>Backup dir <i>/foo</i> to dir <i>/floppy</i>:</dt> 
<dd><b>arj</b> a <i>/floppy/backup</i> <i>/foo</i> -a1 -b2 -r -vvas -w<i>/foo</i> -js -jt -hk</dd> 
<dt>Restore backup on dir <i>/floppy</i> to dir <i>/foo</i>:</dt> 
<dd><b>arj</b> x <i>/floppy/backup</i> <i>/foo</i> -vv -y</dd>
</dl> <h2>SELF-EXTRACTOR ARCHIVES</h2>
<p>If the first two characters of an <b>arj</b> comment are &quot;<b>))</b>&quot; in a self-extractor, then the self-extractor will accept the appended line as its command line.</p>
<p>&quot;<b>)) -o</b>&quot; will force the self-extractor to overwrite existing files.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rearj/">rearj</a></b>(1), <b><a href="/docs/linux/man/1-unarj/">unarj</a></b>(1), <b>arj-register</b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Ola Lundqvist &lt;opal@debian.org&gt; in pod format, then converted by Guillem Jover &lt;guillem@debian.org&gt; to nroff format.</p>
