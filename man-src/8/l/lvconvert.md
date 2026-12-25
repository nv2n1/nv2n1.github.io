---
title: "lvconvert(8)"
name: "lvconvert"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lvconvert/"
description: "lvconvert – Change logical volume layout"
---

<p>lvconvert – Change logical volume layout</p> <h2>SYNOPSIS</h2>
<p>lvconvert option_args position_args [ option_args ] [ position_args ]</p><p>--alloc contiguous|cling|cling_by_tags|normal|anywhere|inherit -b|--background -H|--cache --cachedevice PV --cachemetadataformat auto|1|2 --cachemode writethrough|writeback|passthrough --cachepolicy String --cachepool LV --cachesettings String --cachesize Size[m|UNIT] --cachevol LV -c|--chunksize Size[k|UNIT] --commandprofile String --compression y|n --config String -d|--debug --deduplication y|n --devices PV --devicesfile String --discards passdown|nopassdown|ignore --driverloaded y|n --errorwhenfull y|n -f|--force -h|--help --integritysettings String -i|--interval Number --journal String --lockopt String --longhelp --merge --mergemirrors --mergesnapshot --mergethin --metadataprofile String --mirrorlog core|disk -m|--mirrors [+|-]Number -n|--name String --nohints --nolocking --noudevsync --originname LV --pooldatavdo y|n --poolmetadata LV --poolmetadatasize Size[m|UNIT] --poolmetadataspare y|n --profile String -q|--quiet --raidintegrity y|n --raidintegrityblocksize Number --raidintegritymode String -r|--readahead auto|none|Number -R|--regionsize Size[m|UNIT] --repair --replace PV -k|--setactivationskip y|n -s|--snapshot --splitcache --splitmirrors Number --splitsnapshot --startpoll --stripes Number -I|--stripesize Size[k|UNIT] --swapmetadata -t|--test -T|--thin --thinpool LV --trackchanges --type linear|striped|snapshot|raid|mirror|thin|thin-pool|vdo|vdo-pool|cache|cache-pool|writecache --uncache --usepolicies --vdopool LV --vdosettings String -v|--verbose --version -V|--virtualsize Size[m|UNIT] -W|--wipesignatures y|n -y|--yes -Z|--zero y|n</p><h2>DESCRIPTION</h2>
<p>lvconvert changes the LV type and includes utilities for LV data maintenance. The LV type controls data layout and redundancy. The LV type is also called the segment type or segtype.</p>
<p>To display the current LV type, run the command:</p>
<p><b>lvs -o name,segtype</b> <i>LV</i></p>
<p>In some cases, an LV is a single device mapper (dm) layer above physical devices. In other cases, hidden LVs (dm devices) are layered between the visible LV and physical devices. LVs in the middle layers are called sub LVs. A command run on a visible LV sometimes operates on a sub LV rather than the specified LV. In other cases, a sub LV must be specified directly on the command line.</p>
<p>Sub LVs can be displayed with the command:</p>
<p><b>lvs -a</b></p>
<p>The <b>linear</b> type is equivalent to the <b>striped</b> type when one stripe exists. In that case, the types can sometimes be used interchangeably.</p>
<p>In most cases, the <b>mirror</b> type is deprecated and the <b>raid1</b> type should be used. They are both implementations of mirroring.</p>
<p>Striped raid types are <b>raid0/raid0_meta</b>, <b>raid5</b> (an alias for raid5_ls), <b>raid6</b> (an alias for raid6_zr) and <b>raid10</b> (an alias for raid10_near).</p>
<p>As opposed to mirroring, raid5 and raid6 stripe data and calculate parity blocks. The parity blocks can be used for data block recovery in case devices fail. A maximum number of one device in a raid5 LV may fail, and two in case of raid6. Striped raid types typically rotate the parity and data blocks for performance reasons, thus avoiding contention on a single device. Specific arrangements of parity and data blocks (layouts) can be used to optimize I/O performance, or to convert between raid levels. See <b><a href="/docs/linux/man/7-lvmraid/">lvmraid</a></b>(7) for more information.</p>
<p>Layouts of raid5 rotating parity blocks can be: left-asymmetric (raid5_la), left-symmetric (raid5_ls with alias raid5), right-asymmetric (raid5_ra), right-symmetric (raid5_rs) and raid5_n, which doesn't rotate parity blocks. Layouts of raid6 are: zero-restart (raid6_zr with alias raid6), next-restart (raid6_nr), and next-continue (raid6_nc).</p>
<p>Layouts including _n allow for conversion between raid levels (raid5_n to raid6 or raid5_n to striped/raid0/raid0_meta). Additionally, special raid6 layouts for raid level conversions between raid5 and raid6 are: raid6_ls_6, raid6_rs_6, raid6_la_6 and raid6_ra_6. Those correspond to their raid5 counterparts (e.g. raid5_rs can be directly converted to raid6_rs_6 and vice-versa).</p>
<p>raid10 (an alias for raid10_near) is currently limited to one data copy and even number of sub LVs. This is a mirror group layout, thus a single sub LV may fail per mirror group without data loss.</p>
<p>Striped raid types support converting the layout, their stripesize and their number of stripes.</p>
<p>The striped raid types combined with raid1 allow for conversion from linear → striped/raid0/raid0_meta and vice-versa by e.g. linear ↔ raid1 ↔ raid5_n (then adding stripes) ↔ striped/raid0/raid0_meta.</p> <h2>USAGE</h2>
<p>Convert LV to linear. <br/>
</p>
<p><b>lvconvert</b> <b>--type</b> <b>linear</b> <i>LV</i> <br/>
</p>
<p>[ COMMON_OPTIONS ]</p>
<p>[ <i>PV</i> ... ]</p>
<p>—</p>
<p>Convert LV to striped. <br/>
</p>
<p><b>lvconvert</b> <b>--type</b> <b>striped</b> <i>LV</i> <br/>
</p>
<p>[ <b>-I</b>|<b>--stripesize</b> <i>Size</i>[k|UNIT] ]
<br/>
[ <b>-R</b>|<b>--regionsize</b> <i>Size</i>[m|UNIT] ]
<br/>
[ <b>-i</b>|<b>--interval</b> <i>Number</i> ]
<br/>
[ <b>--stripes</b> <i>Number</i> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>[ <i>PV</i> ... ]</p>
<p>—</p>
<p>Convert LV to type mirror (also see type raid1), <br/>
</p>
<p><b>lvconvert</b> <b>--type</b> <b>mirror</b> <i>LV</i> <br/>
</p>
<p>[ <b>-m</b>|<b>--mirrors</b> [<b>+</b>|<b>-</b>]<i>Number</i> ]
<br/>
[ <b>-I</b>|<b>--stripesize</b> <i>Size</i>[k|UNIT] ]
<br/>
[ <b>-R</b>|<b>--regionsize</b> <i>Size</i>[m|UNIT] ]
<br/>
[ <b>-i</b>|<b>--interval</b> <i>Number</i> ]
<br/>
[ <b>--stripes</b> <i>Number</i> ]
<br/>
[ <b>--mirrorlog</b> <b>core</b>|<b>disk</b> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>[ <i>PV</i> ... ]</p>
<p>—</p>
<p>Convert LV to raid or change raid layout <br/> (a specific raid level must be used, e.g. raid1). <br/>
</p>
<p><b>lvconvert</b> <b>--type</b> <b>raid</b> <i>LV</i> <br/>
</p>
<p>[ <b>-m</b>|<b>--mirrors</b> [<b>+</b>|<b>-</b>]<i>Number</i> ]
<br/>
[ <b>-I</b>|<b>--stripesize</b> <i>Size</i>[k|UNIT] ]
<br/>
[ <b>-R</b>|<b>--regionsize</b> <i>Size</i>[m|UNIT] ]
<br/>
[ <b>-i</b>|<b>--interval</b> <i>Number</i> ]
<br/>
[ <b>--stripes</b> <i>Number</i> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>[ <i>PV</i> ... ]</p>
<p>—</p>
<p>Convert LV to raid1 or mirror, or change number of mirror images. <br/>
</p>
<p><b>lvconvert</b> <b>-m</b>|<b>--mirrors</b> [<b>+</b>|<b>-</b>]<i>Number</i> <i>LV</i> <br/>
</p>
<p>[ <b>-R</b>|<b>--regionsize</b> <i>Size</i>[m|UNIT] ]
<br/>
[ <b>-i</b>|<b>--interval</b> <i>Number</i> ]
<br/>
[ <b>--mirrorlog</b> <b>core</b>|<b>disk</b> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>[ <i>PV</i> ... ]</p>
<p>—</p>
<p>Convert raid LV to change number of stripe images. <br/>
</p>
<p><b>lvconvert</b> <b>--stripes</b> <i>Number</i> <i>LV1</i> <br/>
</p>
<p>[ <b>-i</b>|<b>--interval</b> <i>Number</i> ]
<br/>
[ <b>-R</b>|<b>--regionsize</b> <i>Size</i>[m|UNIT] ]
<br/>
[ <b>-I</b>|<b>--stripesize</b> <i>Size</i>[k|UNIT] ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>[ <i>PV</i> ... ]</p>

<p>LV1 types: raid</p>
<p>—</p>
<p>Convert raid LV to change the stripe size. <br/>
</p>
<p><b>lvconvert</b> <b>-I</b>|<b>--stripesize</b> <i>Size</i>[k|UNIT] <i>LV1</i> <br/>
</p>
<p>[ <b>-i</b>|<b>--interval</b> <i>Number</i> ]
<br/>
[ <b>-R</b>|<b>--regionsize</b> <i>Size</i>[m|UNIT] ]
<br/>
[ COMMON_OPTIONS ]</p>

<p>LV1 types: raid</p>
<p>—</p>
<p>Split images from a raid1 or mirror LV and use them to create a new LV. <br/>
</p>
<p><b>lvconvert</b> <b>--splitmirrors</b> <i>Number</i> <b>-n</b>|<b>--name</b> <i>LV</i><i>_new</i> <i>LV1</i> <br/>
</p>
<p>[ COMMON_OPTIONS ]</p>
<p>[ <i>PV</i> ... ]</p>

<p>LV1 types: cache mirror raid1</p>
<p>—</p>
<p>Split images from a raid1 LV and track changes to origin for later merge. <br/>
</p>
<p><b>lvconvert</b> <b>--splitmirrors</b> <i>Number</i> <b>--trackchanges</b> <i>LV1</i> <br/>
</p>
<p>[ COMMON_OPTIONS ]</p>
<p>[ <i>PV</i> ... ]</p>

<p>LV1 types: cache raid1</p>
<p>—</p>
<p>Merge LV images that were split from a raid1 LV. <br/>
</p>
<p><b>lvconvert</b> <b>--mergemirrors</b> <i>VG</i>|<i>LV1</i>|<i>Tag</i> ... <br/>
</p>
<p>[ COMMON_OPTIONS ]</p>

<p>LV1 types: linear raid</p>
<p>—</p>
<p>Convert LV to a thin LV, using the original LV as an external origin. <br/>
</p>
<p><b>lvconvert</b> <b>--type</b> <b>thin</b> <b>--thinpool</b> <i>LV</i> <i>LV1</i> <br/>
</p>
<p>[ <b>-T</b>|<b>--thin</b> ]
<br/>
[ <b>-c</b>|<b>--chunksize</b> <i>Size</i>[k|UNIT] ]
<br/>
[ <b>-r</b>|<b>--readahead</b> <b>auto</b>|<b>none</b>|<i>Number</i> ]
<br/>
[ <b>-W</b>|<b>--wipesignatures</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>-Z</b>|<b>--zero</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--originname</b> <i>LV</i><i>_new</i> ]
<br/>
[ <b>--poolmetadata</b> <i>LV</i> ]
<br/>
[ <b>--poolmetadatasize</b> <i>Size</i>[m|UNIT] ]
<br/>
[ <b>--poolmetadataspare</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--metadataprofile</b> <i>String</i> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>[ <i>PV</i> ... ]</p>

<p>LV1 types: linear striped cache raid thin zero error</p>
<p>—</p>
<p>Convert LV to a thin LV, using LV as thin-pool data volume. <br/>
</p>
<p><b>lvconvert</b> <b>--type</b> <b>thin</b> <i>LV1</i> <br/>
</p>
<p>[ <b>-T</b>|<b>--thin</b> ]
<br/>
[ <b>-c</b>|<b>--chunksize</b> <i>Size</i>[k|UNIT] ]
<br/>
[ <b>-r</b>|<b>--readahead</b> <b>auto</b>|<b>none</b>|<i>Number</i> ]
<br/>
[ <b>-W</b>|<b>--wipesignatures</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>-Z</b>|<b>--zero</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--poolmetadata</b> <i>LV</i> ]
<br/>
[ <b>--poolmetadatasize</b> <i>Size</i>[m|UNIT] ]
<br/>
[ <b>--poolmetadataspare</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--metadataprofile</b> <i>String</i> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>[ <i>PV</i> ... ]</p>

<p>LV1 types: linear striped cache raid vdo writecache zero error</p>
<p>—</p>
<p>Attach a cache pool to an LV, converts the LV to type cache. <br/>
</p>
<p><b>lvconvert</b> <b>--type</b> <b>cache</b> <b>--cachepool</b> <i>LV</i> <i>LV1</i> <br/>
</p>
<p>[ <b>-H</b>|<b>--cache</b> ]
<br/>
[ <b>-Z</b>|<b>--zero</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>-c</b>|<b>--chunksize</b> <i>Size</i>[k|UNIT] ]
<br/>
[ <b>-r</b>|<b>--readahead</b> <b>auto</b>|<b>none</b>|<i>Number</i> ]
<br/>
[ <b>-W</b>|<b>--wipesignatures</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--cachemetadataformat</b> <b>auto</b>|<b>1</b>|<b>2</b> ]
<br/>
[ <b>--cachemode</b> <b>writethrough</b>|<b>writeback</b>|<b>passthrough</b> ]
<br/>
[ <b>--cachepolicy</b> <i>String</i> ]
<br/>
[ <b>--cachesettings</b> <i>String</i> ]
<br/>
[ <b>--poolmetadata</b> <i>LV</i> ]
<br/>
[ <b>--poolmetadatasize</b> <i>Size</i>[m|UNIT] ]
<br/>
[ <b>--poolmetadataspare</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--metadataprofile</b> <i>String</i> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>[ <i>PV</i> ... ]</p>

<p>LV1 types: linear striped raid thin thinpool vdo vdopool vdopooldata zero error</p>
<p>—</p>
<p>Attach a writecache to an LV, converts the LV to type writecache. <br/>
</p>
<p><b>lvconvert</b> <b>--type</b> <b>writecache</b> <b>--cachevol</b> <i>LV</i> <i>LV1</i> <br/>
</p>
<p>[ <b>--cachesettings</b> <i>String</i> ]
<br/>
[ COMMON_OPTIONS ]</p>

<p>LV1 types: linear striped raid thinpool</p>
<p>—</p>
<p>Attach a cache to an LV, converts the LV to type cache. <br/>
</p>
<p><b>lvconvert</b> <b>--type</b> <b>cache</b> <b>--cachevol</b> <i>LV</i> <i>LV1</i> <br/>
</p>
<p>[ <b>-H</b>|<b>--cache</b> ]
<br/>
[ <b>-Z</b>|<b>--zero</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>-c</b>|<b>--chunksize</b> <i>Size</i>[k|UNIT] ]
<br/>
[ <b>--cachemetadataformat</b> <b>auto</b>|<b>1</b>|<b>2</b> ]
<br/>
[ <b>--cachemode</b> <b>writethrough</b>|<b>writeback</b>|<b>passthrough</b> ]
<br/>
[ <b>--cachepolicy</b> <i>String</i> ]
<br/>
[ <b>--cachesettings</b> <i>String</i> ]
<br/>
[ <b>--poolmetadatasize</b> <i>Size</i>[m|UNIT] ]
<br/>
[ COMMON_OPTIONS ]</p>

<p>LV1 types: linear striped raid thinpool</p>
<p>—</p>
<p>Add a writecache to an LV, using a specified cache device. <br/>
</p>
<p><b>lvconvert</b> <b>--type</b> <b>writecache</b> <b>--cachedevice</b> <i>PV</i> <i>LV1</i> <br/>
</p>
<p>[ <b>--cachesize</b> <i>Size</i>[m|UNIT] ]
<br/>
[ <b>--cachesettings</b> <i>String</i> ]
<br/>
[ COMMON_OPTIONS ]</p>

<p>LV1 types: linear striped raid thinpool</p>
<p>—</p>
<p>Add a cache to an LV, using a specified cache device. <br/>
</p>
<p><b>lvconvert</b> <b>--type</b> <b>cache</b> <b>--cachedevice</b> <i>PV</i> <i>LV1</i> <br/>
</p>
<p>[ <b>-c</b>|<b>--chunksize</b> <i>Size</i>[k|UNIT] ]
<br/>
[ <b>--cachesize</b> <i>Size</i>[m|UNIT] ]
<br/>
[ <b>--cachesettings</b> <i>String</i> ]
<br/>
[ COMMON_OPTIONS ]</p>

<p>LV1 types: linear striped raid thinpool</p>
<p>—</p>
<p>Convert LV to type thin-pool. <br/>
</p>
<p><b>lvconvert</b> <b>--type</b> <b>thin-pool</b> <i>LV1</i> <br/>
</p>
<p>[ <b>-I</b>|<b>--stripesize</b> <i>Size</i>[k|UNIT] ]
<br/>
[ <b>-c</b>|<b>--chunksize</b> <i>Size</i>[k|UNIT] ]
<br/>
[ <b>-r</b>|<b>--readahead</b> <b>auto</b>|<b>none</b>|<i>Number</i> ]
<br/>
[ <b>-W</b>|<b>--wipesignatures</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>-Z</b>|<b>--zero</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--stripes</b> <i>Number</i> ]
<br/>
[ <b>--discards</b> <b>passdown</b>|<b>nopassdown</b>|<b>ignore</b> ]
<br/>
[ <b>--errorwhenfull</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--pooldatavdo</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--compression</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--deduplication</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--vdosettings</b> <i>String</i> ]
<br/>
[ <b>--poolmetadata</b> <i>LV</i> ]
<br/>
[ <b>--poolmetadatasize</b> <i>Size</i>[m|UNIT] ]
<br/>
[ <b>--poolmetadataspare</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--metadataprofile</b> <i>String</i> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>[ <i>PV</i> ... ]</p>

<p>LV1 types: linear striped cache raid vdo writecache zero error</p>
<p>—</p>
<p>Convert LV to type cache-pool. <br/>
</p>
<p><b>lvconvert</b> <b>--type</b> <b>cache-pool</b> <i>LV1</i> <br/>
</p>
<p>[ <b>-Z</b>|<b>--zero</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>-c</b>|<b>--chunksize</b> <i>Size</i>[k|UNIT] ]
<br/>
[ <b>-r</b>|<b>--readahead</b> <b>auto</b>|<b>none</b>|<i>Number</i> ]
<br/>
[ <b>-W</b>|<b>--wipesignatures</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--cachemetadataformat</b> <b>auto</b>|<b>1</b>|<b>2</b> ]
<br/>
[ <b>--cachemode</b> <b>writethrough</b>|<b>writeback</b>|<b>passthrough</b> ]
<br/>
[ <b>--cachepolicy</b> <i>String</i> ]
<br/>
[ <b>--cachesettings</b> <i>String</i> ]
<br/>
[ <b>--poolmetadata</b> <i>LV</i> ]
<br/>
[ <b>--poolmetadatasize</b> <i>Size</i>[m|UNIT] ]
<br/>
[ <b>--poolmetadataspare</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--metadataprofile</b> <i>String</i> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>[ <i>PV</i> ... ]</p>

<p>LV1 types: linear striped raid zero error</p>
<p>—</p>
<p>Convert LV to type vdopool. <br/>
</p>
<p><b>lvconvert</b> <b>--type</b> <b>vdo-pool</b> <i>LV1</i> <br/>
</p>
<p>[ <b>-n</b>|<b>--name</b> <i>LV</i><i>_new</i> ]
<br/>
[ <b>-V</b>|<b>--virtualsize</b> <i>Size</i>[m|UNIT] ]
<br/>
[ <b>-r</b>|<b>--readahead</b> <b>auto</b>|<b>none</b>|<i>Number</i> ]
<br/>
[ <b>-W</b>|<b>--wipesignatures</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>-Z</b>|<b>--zero</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--compression</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--deduplication</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--vdosettings</b> <i>String</i> ]
<br/>
[ <b>--metadataprofile</b> <i>String</i> ]
<br/>
[ COMMON_OPTIONS ]</p>

<p>LV1 types: linear striped cache raid</p>
<p>—</p>
<p>Detach a cache from an LV. <br/>
</p>
<p><b>lvconvert</b> <b>--splitcache</b> <i>LV1</i> <br/>
</p>
<p>[ <b>--cachesettings</b> <i>String</i> ]
<br/>
[ COMMON_OPTIONS ]</p>

<p>LV1 types: cache cachepool thinpool vdopool writecache</p>
<p>—</p>
<p>Merge thin LV into its origin LV. <br/>
</p>
<p><b>lvconvert</b> <b>--mergethin</b> <i>LV1</i> ... <br/>
</p>
<p>[ COMMON_OPTIONS ]</p>

<p>LV1 types: thin</p>
<p>—</p>
<p>Merge COW snapshot LV into its origin. <br/>
</p>
<p><b>lvconvert</b> <b>--mergesnapshot</b> <i>LV1</i> ... <br/>
</p>
<p>[ <b>-i</b>|<b>--interval</b> <i>Number</i> ]
<br/>
[ COMMON_OPTIONS ]</p>

<p>LV1 types: snapshot</p>
<p>—</p>
<p>Combine a former COW snapshot (second arg) with a former <br/> origin LV (first arg) to reverse a splitsnapshot command. <br/>
</p>
<p><b>lvconvert</b> <b>--type</b> <b>snapshot</b> <i>LV</i> <i>LV1</i> <br/>
</p>
<p>[ <b>-s</b>|<b>--snapshot</b> ]
<br/>
[ <b>-c</b>|<b>--chunksize</b> <i>Size</i>[k|UNIT] ]
<br/>
[ <b>-Z</b>|<b>--zero</b> <b>y</b>|<b>n</b> ]
<br/>
[ COMMON_OPTIONS ]</p>

<p>LV1 types: linear striped</p>
<p>—</p>
<p>Replace failed PVs in a raid or mirror LV. <br/> Repair a thin pool. <br/> Repair a cache pool. <br/>
</p>
<p><b>lvconvert</b> <b>--repair</b> <i>LV1</i> <br/>
</p>
<p>[ <b>-i</b>|<b>--interval</b> <i>Number</i> ]
<br/>
[ <b>-k</b>|<b>--setactivationskip</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--usepolicies</b> ]
<br/>
[ <b>--poolmetadataspare</b> <b>y</b>|<b>n</b> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>[ <i>PV</i> ... ]</p>

<p>LV1 types: cache cachepool mirror raid thinpool</p>
<p>—</p>
<p>Replace specific PV(s) in a raid LV with another PV. <br/>
</p>
<p><b>lvconvert</b> <b>--replace</b> <i>PV</i> <i>LV1</i> <br/>
</p>
<p>[ COMMON_OPTIONS ]</p>
<p>[ <i>PV</i> ... ]</p>

<p>LV1 types: raid</p>
<p>—</p>
<p>Poll LV to continue conversion. <br/>
</p>
<p><b>lvconvert</b> <b>--startpoll</b> <i>LV1</i> <br/>
</p>
<p>[ COMMON_OPTIONS ]</p>

<p>LV1 types: mirror raid</p>
<p>—</p>
<p>Add or remove data integrity checksums to raid images. <br/>
</p>
<p><b>lvconvert</b> <b>--raidintegrity</b> <b>y</b>|<b>n</b> <i>LV1</i> <br/>
</p>
<p>[ <b>--raidintegritymode</b> <i>String</i> ]
<br/>
[ <b>--raidintegrityblocksize</b> <i>Number</i> ]
<br/>
[ <b>--integritysettings</b> <i>String</i> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>[ <i>PV</i> ... ]</p>

<p>LV1 types: raid</p>
<p>—</p>
<p>Common options for command:</p>
<p>[ <b>-b</b>|<b>--background</b> ]
<br/>
[ <b>-f</b>|<b>--force</b> ]
<br/>
[ <b>--alloc</b> <b>contiguous</b>|<b>cling</b>|<b>cling_by_tags</b>|<b>normal</b>|<b>anywhere</b>|<b>inherit</b> ]
<br/>
[ <b>--noudevsync</b> ]</p>
<p>Common options for lvm:</p>
<p>[ <b>-d</b>|<b>--debug</b> ]
<br/>
[ <b>-h</b>|<b>--help</b> ]
<br/>
[ <b>-q</b>|<b>--quiet</b> ]
<br/>
[ <b>-t</b>|<b>--test</b> ]
<br/>
[ <b>-v</b>|<b>--verbose</b> ]
<br/>
[ <b>-y</b>|<b>--yes</b> ]
<br/>
[ <b>--commandprofile</b> <i>String</i> ]
<br/>
[ <b>--config</b> <i>String</i> ]
<br/>
[ <b>--devices</b> <i>PV</i> ]
<br/>
[ <b>--devicesfile</b> <i>String</i> ]
<br/>
[ <b>--driverloaded</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--journal</b> <i>String</i> ]
<br/>
[ <b>--lockopt</b> <i>String</i> ]
<br/>
[ <b>--longhelp</b> ]
<br/>
[ <b>--nohints</b> ]
<br/>
[ <b>--nolocking</b> ]
<br/>
[ <b>--profile</b> <i>String</i> ]
<br/>
[ <b>--version</b> ]</p> <h2>OPTIONS</h2>
<p><b>--alloc</b> <b>contiguous</b>|<b>cling</b>|<b>cling_by_tags</b>|<b>normal</b>|<b>anywhere</b>|<b>inherit</b> <br/> Determines the allocation policy when a command needs to allocate Physical Extents (PEs) from the VG. Each VG and LV has an allocation policy which can be changed with vgchange/lvchange, or overridden on the command line. <b>normal</b> applies common sense rules such as not placing parallel stripes on the same PV. <b>inherit</b> applies the VG policy to an LV. <b>contiguous</b> requires new PEs be placed adjacent to existing PEs. <b>cling</b> places new PEs on the same PV as existing PEs in the same stripe of the LV. If there are sufficient PEs for an allocation, but normal does not use them, <b>anywhere</b> will use them even if it reduces performance, e.g. by placing two stripes on the same PV. Optional positional PV args on the command line can also be used to limit which PVs the command will use for allocation. See <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8) for more information about allocation.</p>
<p><b>-b</b>|<b>--background</b> <br/> If the operation requires polling, this option causes the command to return before the operation is complete, and polling is done in the background.</p>
<p><b>-H</b>|<b>--cache</b> <br/> Specifies the command is handling a cache LV or cache pool. See --type cache and --type cache-pool. See <b><a href="/docs/linux/man/7-lvmcache/">lvmcache</a></b>(7) for more information about LVM caching.</p>
<p><b>--cachedevice</b> <i>PV</i> <br/> The name of a device to use for a cache.</p>
<p><b>--cachemetadataformat</b> <b>auto</b>|<b>1</b>|<b>2</b> <br/> Specifies the cache metadata format used by cache target.</p>
<p><b>--cachemode</b> <b>writethrough</b>|<b>writeback</b>|<b>passthrough</b> <br/> Specifies when writes to a cache LV should be considered complete. <b>writeback</b> considers a write complete as soon as it is stored in the cache pool. <b>writethough</b> considers a write complete only when it has been stored in both the cache pool and on the origin LV. While writethrough may be slower for writes, it is more resilient if something should happen to a device associated with the cache pool LV. With <b>passthrough</b>, all reads are served from the origin LV (all reads miss the cache) and all writes are forwarded to the origin LV; additionally, write hits cause cache block invalidates. See <b><a href="/docs/linux/man/7-lvmcache/">lvmcache</a></b>(7) for more information.</p>
<p><b>--cachepolicy</b> <i>String</i> <br/> Specifies the cache policy for a cache LV. See <b><a href="/docs/linux/man/7-lvmcache/">lvmcache</a></b>(7) for more information.</p>
<p><b>--cachepool</b> <i>LV</i> <br/> The name of a cache pool.</p>
<p><b>--cachesettings</b> <i>String</i> <br/> Specifies tunable kernel options for dm-cache or dm-writecache LVs. Use the form 'option=value' or 'option1=value option2=value', or repeat --cachesettings for each option being set. These settings override the default kernel behaviors which are usually adequate. To remove cachesettings and revert to the default kernel behaviors, use --cachesettings 'default' for dm-cache or an empty string --cachesettings '' for dm-writecache. See <b><a href="/docs/linux/man/7-lvmcache/">lvmcache</a></b>(7) for more information.</p>
<p><b>--cachesize</b> <i>Size</i>[m|UNIT] <br/> The size of cache to use.</p>
<p><b>--cachevol</b> <i>LV</i> <br/> The name of a cache volume.</p>
<p><b>-c</b>|<b>--chunksize</b> <i>Size</i>[k|UNIT] <br/> The size of chunks in a snapshot, cache pool or thin pool. For snapshots, the value must be a power of 2 between 4 KiB and 512 KiB and the default value is 4. For a cache pool the value must be between 32 KiB and 1 GiB and the default value is 64. For a thin pool the value must be between 64 KiB and 1 GiB and the default value starts with 64 and scales up to fit the pool metadata size within 128 MiB, if the pool metadata size is not specified. The value must be a multiple of 64 KiB. See <b><a href="/docs/linux/man/7-lvmthin/">lvmthin</a></b>(7) and <b><a href="/docs/linux/man/7-lvmcache/">lvmcache</a></b>(7) for more information.</p>
<p><b>--commandprofile</b> <i>String</i> <br/> The command profile to use for command configuration. See <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) for more information about profiles.</p>
<p><b>--compression</b> <b>y</b>|<b>n</b> <br/> Controls whether compression is enabled or disable for VDO volume. See <b><a href="/docs/linux/man/7-lvmvdo/">lvmvdo</a></b>(7) for more information about VDO usage.</p>
<p><b>--config</b> <i>String</i> <br/> Config settings for the command. These override <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) settings. The String arg uses the same format as <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5), or may use section/field syntax. See <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) for more information about config.</p>
<p><b>-d</b>|<b>--debug</b> ... <br/> Set debug level. Repeat from 1 to 6 times to increase the detail of messages sent to the log file and/or syslog (if configured).</p>
<p><b>--deduplication</b> <b>y</b>|<b>n</b> <br/> Controls whether deduplication is enabled or disable for VDO volume. See <b><a href="/docs/linux/man/7-lvmvdo/">lvmvdo</a></b>(7) for more information about VDO usage.</p>
<p><b>--devices</b> <i>PV</i> <br/> Restricts the devices that are visible and accessible to the command. Devices not listed will appear to be missing. This option can be repeated, or accepts a comma separated list of devices. This overrides the devices file.</p>
<p><b>--devicesfile</b> <i>String</i> <br/> A file listing devices that LVM should use. The file must exist in <i>/etc/lvm/devices/</i> and is managed with the <b>lvmdevices</b>(8) command. This overrides the <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) <b>devices/devicesfile</b> and <b>devices/use_devicesfile</b> settings.</p>
<p><b>--discards</b> <b>passdown</b>|<b>nopassdown</b>|<b>ignore</b> <br/> Specifies how the device-mapper thin pool layer in the kernel should handle discards. <b>ignore</b> causes the thin pool to ignore discards. <b>nopassdown</b> causes the thin pool to process discards itself to allow reuse of unneeded extents in the thin pool. <b>passdown</b> causes the thin pool to process discards itself (like nopassdown) and pass the discards to the underlying device. See <b><a href="/docs/linux/man/7-lvmthin/">lvmthin</a></b>(7) for more information.</p>
<p><b>--driverloaded</b> <b>y</b>|<b>n</b> <br/> If set to no, the command will not attempt to use device-mapper. For testing and debugging.</p>
<p><b>--errorwhenfull</b> <b>y</b>|<b>n</b> <br/> Specifies thin pool behavior when data space is exhausted. When yes, device-mapper will immediately return an error when a thin pool is full and an I/O request requires space. When no, device-mapper will queue these I/O requests for a period of time to allow the thin pool to be extended. Errors are returned if no space is available after the timeout. (Also see dm-thin-pool kernel module option no_space_timeout.) See <b><a href="/docs/linux/man/7-lvmthin/">lvmthin</a></b>(7) for more information.</p>
<p><b>-f</b>|<b>--force</b> ... <br/> Override various checks, confirmations and protections. Use with extreme caution.</p>
<p><b>-h</b>|<b>--help</b> <br/> Display help text.</p>
<p><b>--integritysettings</b> <i>String</i> <br/> Specifies tunable kernel options for dm-integrity. See <b><a href="/docs/linux/man/7-lvmraid/">lvmraid</a></b>(7) for more information.</p>
<p><b>-i</b>|<b>--interval</b> <i>Number</i> <br/> Report progress at regular intervals.</p>
<p><b>--journal</b> <i>String</i> <br/> Record information in the systemd journal. This information is in addition to information enabled by the lvm.conf log/journal setting. command: record information about the command. output: record the default command output. debug: record full command debugging.</p>
<p><b>--lockopt</b> <i>String</i> <br/> Used to pass options for special cases to lvmlockd. See <b><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a></b>(8) for more information.</p>
<p><b>--longhelp</b> <br/> Display long help text.</p>
<p><b>--merge</b> <br/> An alias for --mergethin, --mergemirrors, or --mergesnapshot, depending on the type of LV.</p>
<p><b>--mergemirrors</b> <br/> Merge LV images that were split from a raid1 LV. See --splitmirrors with --trackchanges.</p>
<p><b>--mergesnapshot</b> <br/> Merge COW snapshot LV into its origin. When merging a snapshot, if both the origin and snapshot LVs are not open, the merge will start immediately. Otherwise, the merge will start the first time either the origin or snapshot LV are activated and both are closed. Merging a snapshot into an origin that cannot be closed, for example a root filesystem, is deferred until the next time the origin volume is activated. When merging starts, the resulting LV will have the origin's name, minor number and UUID. While the merge is in progress, reads or writes to the origin appear as being directed to the snapshot being merged. When the merge finishes, the merged snapshot is removed. Multiple snapshots may be specified on the command line or a @tag may be used to specify multiple snapshots be merged to their respective origin.</p>
<p><b>--mergethin</b> <br/> Merge thin LV into its origin LV. The origin thin LV takes the content of the thin snapshot, and the thin snapshot LV is removed. See <b><a href="/docs/linux/man/7-lvmthin/">lvmthin</a></b>(7) for more information.</p>
<p><b>--metadataprofile</b> <i>String</i> <br/> The metadata profile to use for command configuration. See <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) for more information about profiles.</p>
<p><b>--mirrorlog</b> <b>core</b>|<b>disk</b> <br/> Specifies the type of mirror log for LVs with the &quot;mirror&quot; type (does not apply to the &quot;raid1&quot; type.) <b>disk</b> is a persistent log and requires a small amount of storage space, usually on a separate device from the data being mirrored. <b>core</b> is not persistent; the log is kept only in memory. In this case, the mirror must be synchronized (by copying LV data from the first device to others) each time the LV is activated, e.g. after reboot. <b>mirrored</b> is a persistent log that is itself mirrored, but should be avoided. Instead, use the raid1 type for log redundancy.</p>
<p><b>-m</b>|<b>--mirrors</b> [<b>+</b>|<b>-</b>]<i>Number</i> <br/> Specifies the number of mirror images in addition to the original LV image, e.g. --mirrors 1 means there are two images of the data, the original and one mirror image. Optional positional PV args on the command line can specify the devices the images should be placed on. There are two mirroring implementations: &quot;raid1&quot; and &quot;mirror&quot;. These are the names of the corresponding LV types, or &quot;segment types&quot;. Use the --type option to specify which to use (raid1 is default, and mirror is legacy) Use <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) <b>global/mirror_segtype_default</b> and global/raid10_segtype_default to configure the default types. The plus prefix <b>+</b> can be used, in which case the number is added to the current number of images, or the minus prefix <b>-</b> can be used, in which case the number is subtracted from the current number of images. See <b><a href="/docs/linux/man/7-lvmraid/">lvmraid</a></b>(7) for more information.</p>
<p><b>-n</b>|<b>--name</b> <i>String</i> <br/> Specifies the name of a new LV. When unspecified, a default name of &quot;lvol#&quot; is generated, where # is a number generated by LVM.</p>
<p><b>--nohints</b> <br/> Do not use the hints file to locate devices for PVs. A command may read more devices to find PVs when hints are not used. The command will still perform standard hint file invalidation where appropriate.</p>
<p><b>--nolocking</b> <br/> Disable locking. Use with caution, concurrent commands may produce incorrect results.</p>
<p><b>--noudevsync</b> <br/> Disables udev synchronization. The process will not wait for notification from udev. It will continue irrespective of any possible udev processing in the background. Only use this if udev is not running or has rules that ignore the devices LVM creates.</p>
<p><b>--originname</b> <i>LV</i> <br/> Specifies the name to use for the external origin LV when converting an LV to a thin LV. The LV being converted becomes a read-only external origin with this name.</p>
<p><b>--pooldatavdo</b> <b>y</b>|<b>n</b> <br/> Use VDO type volume for pool data volume.</p>
<p><b>--poolmetadata</b> <i>LV</i> <br/> The name of a an LV to use for storing pool metadata.</p>
<p><b>--poolmetadatasize</b> <i>Size</i>[m|UNIT] <br/> Specifies the size of the new pool metadata LV.</p>
<p><b>--poolmetadataspare</b> <b>y</b>|<b>n</b> <br/> Enable or disable the automatic creation and management of a spare pool metadata LV in the VG. A spare metadata LV is reserved space that can be used when repairing a pool.</p>
<p><b>--profile</b> <i>String</i> <br/> An alias for --commandprofile or --metadataprofile, depending on the command.</p>
<p><b>-q</b>|<b>--quiet</b> ... <br/> Suppress output and log messages. Overrides --debug and --verbose. Repeat once to also suppress any prompts with answer 'no'.</p>
<p><b>--raidintegrity</b> <b>y</b>|<b>n</b> <br/> Enable or disable data integrity checksums for raid images.</p>
<p><b>--raidintegrityblocksize</b> <i>Number</i> <br/> The block size to use for dm-integrity on raid images. The integrity block size should usually match the device logical block size, or the file system block size. It may be less than the file system block size, but not less than the device logical block size. Possible values: 512, 1024, 2048, 4096.</p>
<p><b>--raidintegritymode</b> <i>String</i> <br/> Use a journal (default) or bitmap for keeping integrity checksums consistent in case of a crash. The bitmap areas are recalculated after a crash, so corruption in those areas would not be detected. A journal does not have this problem. The journal mode doubles writes to storage, but can improve performance for scattered writes packed into a single journal write. bitmap mode can in theory achieve full write throughput of the device, but would not benefit from the potential scattered write optimization.</p>
<p><b>-r</b>|<b>--readahead</b> <b>auto</b>|<b>none</b>|<i>Number</i> <br/> Sets read ahead sector count of an LV. <b>auto</b> is the default which allows the kernel to choose a suitable value automatically. <b>none</b> is equivalent to zero.</p>
<p><b>-R</b>|<b>--regionsize</b> <i>Size</i>[m|UNIT] <br/> Size of each raid or mirror synchronization region. <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) <b>activation/raid_region_size</b> can be used to configure a default.</p>
<p><b>--repair</b> <br/> Replace failed PVs in a raid or mirror LV, or run a repair utility on a thin pool. See <b><a href="/docs/linux/man/7-lvmraid/">lvmraid</a></b>(7) and <b><a href="/docs/linux/man/7-lvmthin/">lvmthin</a></b>(7) for more information.</p>
<p><b>--replace</b> <i>PV</i> <br/> Replace a specific PV in a raid LV with another PV. The new PV to use can be optionally specified after the LV. Multiple PVs can be replaced by repeating this option. See <b><a href="/docs/linux/man/7-lvmraid/">lvmraid</a></b>(7) for more information.</p>
<p><b>-k</b>|<b>--setactivationskip</b> <b>y</b>|<b>n</b> <br/> Persistently sets (yes) or clears (no) the &quot;activation skip&quot; flag on an LV. An LV with this flag set is not activated unless the --ignoreactivationskip option is used by the activation command. This flag is set by default on new thin snapshot LVs. The flag is not applied to deactivation. The current value of the flag is indicated in the lvs lv_attr bits.</p>
<p><b>-s</b>|<b>--snapshot</b> <br/> Combine a former COW snapshot LV with a former origin LV to reverse a previous --splitsnapshot command.</p>
<p><b>--splitcache</b> <br/> Separates a cache pool from a cache LV, and keeps the unused cache pool LV. Before the separation, the cache is flushed. Also see --uncache.</p>
<p><b>--splitmirrors</b> <i>Number</i> <br/> Splits the specified number of images from a raid1 or mirror LV and uses them to create a new LV. If --trackchanges is also specified, changes to the raid1 LV are tracked while the split LV remains detached. If --name is specified, then the images are permanently split from the original LV and changes are not tracked.</p>
<p><b>--splitsnapshot</b> <br/> Separates a COW snapshot from its origin LV. The LV that is split off contains the chunks that differ from the origin LV along with metadata describing them. This LV can be wiped and then destroyed with lvremove.</p>
<p><b>--startpoll</b> <br/> Start polling an LV to continue processing a conversion.</p>
<p><b>--stripes</b> <i>Number</i> <br/> Specifies the number of stripes in a striped LV. This is the number of PVs (devices) that a striped LV is spread across. Data that appears sequential in the LV is spread across multiple devices in units of the stripe size (see --stripesize). This does not apply to existing allocated space, only newly allocated space can be striped.</p>
<p><b>-I</b>|<b>--stripesize</b> <i>Size</i>[k|UNIT] <br/> The amount of data that is written to one device before moving to the next in a striped LV.</p>
<p><b>--swapmetadata</b> <br/> Extracts the metadata LV from a pool and replaces it with another specified LV. The extracted LV is preserved and given the name of the LV that replaced it. Use for repair only. When the metadata LV is swapped out of the pool, it can be activated directly and used with thin provisioning tools: <b><a href="/docs/linux/man/8-cache_dump/">cache_dump</a></b>(8), <b><a href="/docs/linux/man/8-cache_repair/">cache_repair</a></b>(8), <b><a href="/docs/linux/man/8-cache_restore/">cache_restore</a></b>(8), <b><a href="/docs/linux/man/8-thin_dump/">thin_dump</a></b>(8), <b><a href="/docs/linux/man/8-thin_repair/">thin_repair</a></b>(8), <b><a href="/docs/linux/man/8-thin_restore/">thin_restore</a></b>(8).</p>
<p><b>-t</b>|<b>--test</b> <br/> Run in test mode. Commands will not update metadata. This is implemented by disabling all metadata writing but nevertheless returning success to the calling function. This may lead to unusual error messages in multi-stage operations if a tool relies on reading back metadata it believes has changed but hasn't.</p>
<p><b>-T</b>|<b>--thin</b> <br/> Specifies the command is handling a thin LV or thin pool. See --type thin, --type thin-pool, and --virtualsize. See <b><a href="/docs/linux/man/7-lvmthin/">lvmthin</a></b>(7) for more information about LVM thin provisioning.</p>
<p><b>--thinpool</b> <i>LV</i> <br/> The name of a thin pool LV.</p>
<p><b>--trackchanges</b> <br/> Can be used with --splitmirrors on a raid1 LV. This causes changes to the original raid1 LV to be tracked while the split images remain detached. This is a temporary state that allows the read-only detached image to be merged efficiently back into the raid1 LV later. Only the regions with changed data are resynchronized during merge. While a raid1 LV is tracking changes, operations on it are limited to merging the split image (see --mergemirrors) or permanently splitting the image (see --splitmirrors with --name.</p>
<p><b>--type</b> <b>linear</b>|<b>striped</b>|<b>snapshot</b>|<b>raid</b>|<b>mirror</b>|<b>thin</b>|<b>thin-pool</b>|<b>vdo</b>|<b>vdo-pool</b>|<b>cache</b>|<b>cache-pool</b>|<b>writecache</b> <br/> The LV type, also known as &quot;segment type&quot; or &quot;segtype&quot;. See usage descriptions for the specific ways to use these types. For more information about redundancy and performance (<b>raid</b>&lt;N&gt;, <b>mirror</b>, <b>striped</b>, <b>linear</b>) see <b><a href="/docs/linux/man/7-lvmraid/">lvmraid</a></b>(7). For thin provisioning (<b>thin</b>, <b>thin-pool</b>) see <b><a href="/docs/linux/man/7-lvmthin/">lvmthin</a></b>(7). For performance caching (<b>cache</b>, <b>cache-pool</b>) see <b><a href="/docs/linux/man/7-lvmcache/">lvmcache</a></b>(7). For copy-on-write snapshots (<b>snapshot</b>) see usage definitions. For VDO (<b>vdo</b>) see <b><a href="/docs/linux/man/7-lvmvdo/">lvmvdo</a></b>(7). Several commands omit an explicit type option because the type is inferred from other options or shortcuts (e.g. --stripes, --mirrors, --snapshot, --virtualsize, --thin, --cache, --vdo). Use inferred types with care because it can lead to unexpected results.</p>
<p><b>--uncache</b> <br/> Separates a cache pool from a cache LV, and deletes the unused cache pool LV. Before the separation, the cache is flushed. Also see --splitcache.</p>
<p><b>--usepolicies</b> <br/> Perform an operation according to the policy configured in <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) or a profile.</p>
<p><b>--vdopool</b> <i>LV</i> <br/> The name of a VDO pool LV. See <b><a href="/docs/linux/man/7-lvmvdo/">lvmvdo</a></b>(7) for more information about VDO usage.</p>
<p><b>--vdosettings</b> <i>String</i> <br/> Specifies tunable VDO options for VDO LVs. Use the form 'option=value' or 'option1=value option2=value', or repeat --vdosettings for each option being set. These settings override the default VDO behaviors. To remove vdosettings and revert to the default VDO behaviors, use --vdosettings 'default'. See <b><a href="/docs/linux/man/7-lvmvdo/">lvmvdo</a></b>(7) for more information.</p>
<p><b>-v</b>|<b>--verbose</b> ... <br/> Set verbose level. Repeat from 1 to 4 times to increase the detail of messages sent to stdout and stderr.</p>
<p><b>--version</b> <br/> Display version information.</p>
<p><b>-V</b>|<b>--virtualsize</b> <i>Size</i>[m|UNIT] <br/> The virtual size of a new thin LV. See <b><a href="/docs/linux/man/7-lvmthin/">lvmthin</a></b>(7) for more information about LVM thin provisioning. Using virtual size (-V) and actual size (-L) together creates a sparse LV. <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) <b>global/sparse_segtype_default</b> determines the default segment type used to create a sparse LV. Anything written to a sparse LV will be returned when reading from it. Reading from other areas of the LV will return blocks of zeros. When using a snapshot to create a sparse LV, a hidden virtual device is created using the zero target, and the LV has the suffix _vorigin. Snapshots are less efficient than thin provisioning when creating large sparse LVs (GiB).</p>
<p><b>-W</b>|<b>--wipesignatures</b> <b>y</b>|<b>n</b> <br/> Controls detection and subsequent wiping of signatures on new LVs. There is a prompt for each signature detected to confirm its wiping (unless --yes is used to override confirmations.) When not specified, signatures are wiped whenever zeroing is done (see --zero). This behaviour can be configured with <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) <b>allocation/wipe_signatures_when_zeroing_new_lvs</b>. If blkid wiping is used (<b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) <b>allocation/use_blkid_wiping</b>) and LVM is compiled with blkid wiping support, then the <a href="/docs/linux/man/8-blkid/">blkid</a>(8) library is used to detect the signatures (use blkid -k to list the signatures that are recognized). Otherwise, native LVM code is used to detect signatures (only MD RAID, swap and LUKS signatures are detected in this case.) The LV is not wiped if the read only flag is set.</p>
<p><b>-y</b>|<b>--yes</b> <br/> Do not prompt for confirmation interactively but always assume the answer yes. Use with extreme caution. (For automatic no, see -qq.)</p>
<p><b>-Z</b>|<b>--zero</b> <b>y</b>|<b>n</b> <br/> For snapshots, this controls zeroing of the first 4 KiB of data in the snapshot. If the LV is read-only, the snapshot will not be zeroed. For thin pools, this controls zeroing of provisioned blocks. Provisioning of large zeroed chunks negatively impacts performance.</p> <h2>VARIABLES</h2>
<dl> 
<dt><i>VG</i></dt> 
<dd>Volume Group name. See <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8) for valid names.</dd> 
<dt><i>LV</i></dt> 
<dd>Logical Volume name. See <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8) for valid names. An LV positional arg generally includes the VG name and LV name, e.g. VG/LV. LV1 indicates the LV must have a specific type, where the accepted LV types are listed. (raid represents raid&lt;N&gt; type).</dd> 
<dt><i>PV</i></dt> 
<dd>Physical Volume name, a device path under /dev. For commands managing physical extents, a PV positional arg generally accepts a suffix indicating a range (or multiple ranges) of physical extents (PEs). When the first PE is omitted, it defaults to the start of the device, and when the last PE is omitted it defaults to end. Start and end range (inclusive): <i>PV</i>[<b>:</b><i>PE</i><b>-</b><i>PE</i>]... Start and length range (counting from 0): <i>PV</i>[<b>:</b><i>PE</i><b>+</b><i>PE</i>]...</dd> 
<dt><i>Tag</i></dt> 
<dd>Tag name. See <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8) for information about tag names and using tags in place of a VG, LV or PV.</dd> 
<dt><i>String</i></dt> 
<dd>See the option description for information about the string content.</dd> 
<dt><i>Size</i>[UNIT]</dt> 
<dd>Size is an input number that accepts an optional unit. Input units are always treated as base two values, regardless of capitalization, e.g. 'k' and 'K' both refer to 1024. The default input unit is specified by letter, followed by |UNIT. UNIT represents other possible input units: <b>b</b>|<b>B</b> is bytes, <b>s</b>|<b>S</b> is sectors of 512 bytes, <b>k</b>|<b>K</b> is KiB, <b>m</b>|<b>M</b> is MiB, <b>g</b>|<b>G</b> is GiB, <b>t</b>|<b>T</b> is TiB, <b>p</b>|<b>P</b> is PiB, <b>e</b>|<b>E</b> is EiB. (This should not be confused with the output control --units, where capital letters mean multiple of 1000.)</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>See <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8) for information about environment variables used by lvm. For example, LVM_VG_NAME can generally be substituted for a required VG parameter.</p> <h2>ADVANCED USAGE</h2>
<p>Alternate command forms, advanced command usage, and listing of all valid syntax for completeness.</p>
<p>Change the region size of an LV. <br/>
</p>
<p><b>lvconvert</b> <b>-R</b>|<b>--regionsize</b> <i>Size</i>[m|UNIT] <i>LV1</i> <br/>
</p>
<p>[ COMMON_OPTIONS ]</p>

<p>LV1 types: raid</p>
<p>—</p>
<p>Change the type of mirror log used by a mirror LV. <br/>
</p>
<p><b>lvconvert</b> <b>--mirrorlog</b> <b>core</b>|<b>disk</b> <i>LV1</i> <br/>
</p>
<p>[ COMMON_OPTIONS ]</p>
<p>[ <i>PV</i> ... ]</p>

<p>LV1 types: mirror</p>
<p>—</p>
<p>Convert LV to a thin LV, using the original LV as an external origin. <br/>
</p>
<p><b>lvconvert</b> <b>-T</b>|<b>--thin</b> <b>--thinpool</b> <i>LV</i> <i>LV1</i> <br/>
</p>
<p>[ <b>--type thin</b> ] (implied)
<br/>
[ <b>-c</b>|<b>--chunksize</b> <i>Size</i>[k|UNIT] ]
<br/>
[ <b>-r</b>|<b>--readahead</b> <b>auto</b>|<b>none</b>|<i>Number</i> ]
<br/>
[ <b>-W</b>|<b>--wipesignatures</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>-Z</b>|<b>--zero</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--originname</b> <i>LV</i><i>_new</i> ]
<br/>
[ <b>--poolmetadata</b> <i>LV</i> ]
<br/>
[ <b>--poolmetadatasize</b> <i>Size</i>[m|UNIT] ]
<br/>
[ <b>--poolmetadataspare</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--metadataprofile</b> <i>String</i> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>[ <i>PV</i> ... ]</p>

<p>LV1 types: linear striped cache raid thin zero error</p>
<p>—</p>
<p>Convert LV to a thin LV, using LV as thin-pool data volume. <br/>
</p>
<p><b>lvconvert</b> <b>-T</b>|<b>--thin</b> <i>LV1</i> <br/>
</p>
<p>[ <b>--type thin</b> ] (implied)
<br/>
[ <b>-c</b>|<b>--chunksize</b> <i>Size</i>[k|UNIT] ]
<br/>
[ <b>-r</b>|<b>--readahead</b> <b>auto</b>|<b>none</b>|<i>Number</i> ]
<br/>
[ <b>-W</b>|<b>--wipesignatures</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>-Z</b>|<b>--zero</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--poolmetadata</b> <i>LV</i> ]
<br/>
[ <b>--poolmetadatasize</b> <i>Size</i>[m|UNIT] ]
<br/>
[ <b>--poolmetadataspare</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--metadataprofile</b> <i>String</i> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>[ <i>PV</i> ... ]</p>

<p>LV1 types: linear striped cache raid vdo writecache zero error</p>
<p>—</p>
<p>Attach a cache pool to an LV. <br/>
</p>
<p><b>lvconvert</b> <b>-H</b>|<b>--cache</b> <b>--cachepool</b> <i>LV</i> <i>LV1</i> <br/>
</p>
<p>[ <b>--type cache</b> ] (implied)
<br/>
[ <b>-Z</b>|<b>--zero</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>-c</b>|<b>--chunksize</b> <i>Size</i>[k|UNIT] ]
<br/>
[ <b>-r</b>|<b>--readahead</b> <b>auto</b>|<b>none</b>|<i>Number</i> ]
<br/>
[ <b>-W</b>|<b>--wipesignatures</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--cachemetadataformat</b> <b>auto</b>|<b>1</b>|<b>2</b> ]
<br/>
[ <b>--cachemode</b> <b>writethrough</b>|<b>writeback</b>|<b>passthrough</b> ]
<br/>
[ <b>--cachepolicy</b> <i>String</i> ]
<br/>
[ <b>--cachesettings</b> <i>String</i> ]
<br/>
[ <b>--poolmetadata</b> <i>LV</i> ]
<br/>
[ <b>--poolmetadatasize</b> <i>Size</i>[m|UNIT] ]
<br/>
[ <b>--poolmetadataspare</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--metadataprofile</b> <i>String</i> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>[ <i>PV</i> ... ]</p>

<p>LV1 types: linear striped raid thin thinpool vdo vdopool vdopooldata zero error</p>
<p>—</p>
<p>Attach a cache to an LV, converts the LV to type cache. <br/>
</p>
<p><b>lvconvert</b> <b>-H</b>|<b>--cache</b> <b>--cachevol</b> <i>LV</i> <i>LV1</i> <br/>
</p>
<p>[ <b>-Z</b>|<b>--zero</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>-c</b>|<b>--chunksize</b> <i>Size</i>[k|UNIT] ]
<br/>
[ <b>--cachemetadataformat</b> <b>auto</b>|<b>1</b>|<b>2</b> ]
<br/>
[ <b>--cachemode</b> <b>writethrough</b>|<b>writeback</b>|<b>passthrough</b> ]
<br/>
[ <b>--cachepolicy</b> <i>String</i> ]
<br/>
[ <b>--cachesettings</b> <i>String</i> ]
<br/>
[ <b>--poolmetadatasize</b> <i>Size</i>[m|UNIT] ]
<br/>
[ COMMON_OPTIONS ]</p>

<p>LV1 types: linear striped raid thinpool</p>
<p>—</p>
<p>Convert LV to type vdopool. <br/>
</p>
<p><b>lvconvert</b> <b>--vdopool</b> <i>LV</i> <br/>
</p>
<p>[ <b>--type vdo-pool</b> ] (implied)
<br/>
[ <b>-r</b>|<b>--readahead</b> <b>auto</b>|<b>none</b>|<i>Number</i> ]
<br/>
[ <b>-W</b>|<b>--wipesignatures</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>-Z</b>|<b>--zero</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>-n</b>|<b>--name</b> <i>LV</i><i>_new</i> ]
<br/>
[ <b>-V</b>|<b>--virtualsize</b> <i>Size</i>[m|UNIT] ]
<br/>
[ <b>--compression</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--deduplication</b> <b>y</b>|<b>n</b> ]
<br/>
[ <b>--vdosettings</b> <i>String</i> ]
<br/>
[ <b>--metadataprofile</b> <i>String</i> ]
<br/>
[ COMMON_OPTIONS ]</p>
<p>—</p>
<p>Detach and delete a cache from an LV. <br/>
</p>
<p><b>lvconvert</b> <b>--uncache</b> <i>LV1</i> <br/>
</p>
<p>[ <b>--cachesettings</b> <i>String</i> ]
<br/>
[ COMMON_OPTIONS ]</p>

<p>LV1 types: cache thinpool vdopool writecache</p>
<p>—</p>
<p>Swap metadata LV in a thin pool or cache pool (for repair only). <br/>
</p>
<p><b>lvconvert</b> <b>--swapmetadata</b> <b>--poolmetadata</b> <i>LV</i> <i>LV1</i> <br/>
</p>
<p>[ <b>-c</b>|<b>--chunksize</b> <i>Size</i>[k|UNIT] ]
<br/>
[ COMMON_OPTIONS ]</p>

<p>LV1 types: cachepool thinpool</p>
<p>—</p>
<p>Merge LV that was split from a mirror (variant, use --mergemirrors). <br/> Merge thin LV into its origin LV (variant, use --mergethin). <br/> Merge COW snapshot LV into its origin (variant, use --mergesnapshot). <br/>
</p>
<p><b>lvconvert</b> <b>--merge</b> <i>VG</i>|<i>LV1</i>|<i>Tag</i> ... <br/>
</p>
<p>[ <b>-i</b>|<b>--interval</b> <i>Number</i> ]
<br/>
[ COMMON_OPTIONS ]</p>

<p>LV1 types: linear striped snapshot raid thin</p>
<p>—</p>
<p>Separate a COW snapshot from its origin LV. <br/>
</p>
<p><b>lvconvert</b> <b>--splitsnapshot</b> <i>LV1</i> <br/>
</p>
<p>[ COMMON_OPTIONS ]</p>

<p>LV1 types: snapshot</p>
<p>—</p>
<p>Combine a former COW snapshot (second arg) with a former <br/> origin LV (first arg) to reverse a splitsnapshot command. <br/>
</p>
<p><b>lvconvert</b> <b>-s</b>|<b>--snapshot</b> <i>LV</i> <i>LV1</i> <br/>
</p>
<p>[ <b>--type snapshot</b> ] (implied)
<br/>
[ <b>-c</b>|<b>--chunksize</b> <i>Size</i>[k|UNIT] ]
<br/>
[ <b>-Z</b>|<b>--zero</b> <b>y</b>|<b>n</b> ]
<br/>
[ COMMON_OPTIONS ]</p>

<p>LV1 types: linear striped</p>
<p>—</p>
<p>Poll LV to continue conversion (also see --startpoll) <br/> or waits till conversion/mirror syncing is finished <br/>
</p>
<p><b>lvconvert</b> <i>LV1</i> <br/>
</p>
<p>[ COMMON_OPTIONS ]</p>

<p>LV1 types: mirror raid</p>
<p>—</p> <h2>NOTES</h2>
<p>This previous command syntax would perform two different operations: <br/> <b>lvconvert --thinpool</b> <i>LV1</i> <b>--poolmetadata</b> <i>LV2</i> <br/> If LV1 was not a thin pool, the command would convert LV1 to a thin pool, optionally using a specified LV for metadata. But, if LV1 was already a thin pool, the command would swap the current metadata LV with LV2 (for repair purposes.)</p>
<p>In the same way, this previous command syntax would perform two different operations: <br/> <b>lvconvert --cachepool</b> <i>LV1</i> <b>--poolmetadata</b> <i>LV2</i> <br/> If LV1 was not a cache pool, the command would convert LV1 to a cache pool, optionally using a specified LV for metadata. But, if LV1 was already a cache pool, the command would swap the current metadata LV with LV2 (for repair purposes.)</p> <h2>EXAMPLES</h2>
<p>Convert a linear LV to a two-way mirror LV. <br/> <b>lvconvert --type mirror --mirrors 1 vg/lvol1</b></p>
<p>Convert a linear LV to a two-way RAID1 LV. <br/> <b>lvconvert --type raid1 --mirrors 1 vg/lvol1</b></p>
<p>Convert a mirror LV to use an in-memory log. <br/> <b>lvconvert --mirrorlog core vg/lvol1</b></p>
<p>Convert a mirror LV to use a disk log. <br/> <b>lvconvert --mirrorlog disk vg/lvol1</b></p>
<p>Convert a mirror or raid1 LV to a linear LV. <br/> <b>lvconvert --type linear vg/lvol1</b></p>
<p>Convert a mirror LV to a raid1 LV with the same number of images. <br/> <b>lvconvert --type raid1 vg/lvol1</b></p>
<p>Convert a linear LV to a two-way mirror LV, allocating new extents from specific PV ranges. <br/> <b>lvconvert --mirrors 1 vg/lvol1 /dev/sda:0-15 /dev/sdb:0-15</b></p>
<p>Convert a mirror LV to a linear LV, freeing physical extents from a specific PV. <br/> <b>lvconvert --type linear vg/lvol1 /dev/sda</b></p>
<p>Split one image from a mirror or raid1 LV, making it a new LV. <br/> <b>lvconvert --splitmirrors 1 --name lv_split vg/lvol1</b></p>
<p>Split one image from a raid1 LV, and track changes made to the raid1 LV while the split image remains detached. <br/> <b>lvconvert --splitmirrors 1 --trackchanges vg/lvol1</b></p>
<p>Merge an image (that was previously created with --splitmirrors and --trackchanges) back into the original raid1 LV. <br/> <b>lvconvert --mergemirrors vg/lvol1_rimage_1</b></p>
<p>Replace PV /dev/sdb1 with PV /dev/sdf1 in a raid1/4/5/6/10 LV. <br/> <b>lvconvert --replace /dev/sdb1 vg/lvol1 /dev/sdf1</b></p>
<p>Replace 3 PVs /dev/sd[b-d]1 with PVs /dev/sd[f-h]1 in a raid1 LV. <br/> <b>lvconvert --replace /dev/sdb1 --replace /dev/sdc1 --replace /dev/sdd1</b></p>
<p><b>vg/lvol1 /dev/sd[fgh]1</b></p>
<p>Replace the maximum of 2 PVs /dev/sd[bc]1 with PVs /dev/sd[gh]1 in a raid6 LV. <br/> <b>lvconvert --replace /dev/sdb1 --replace /dev/sdc1 vg/lvol1 /dev/sd[gh]1</b></p>
<p>Convert a thick LV into a thin-pool data volume and continue using this LV through thinLV and for the conversion set the pool metadata size to 1GiB. <br/> <b>lvconvert --type thin --poolmetadatasize 1G vg/lvol1</b></p>
<p>Convert an LV into a thin-pool with VDO deduplication and compression for storing its data. <br/> <b>lvconvert --type thin-pool --pooldatavdo y vg/lvol1</b></p>
<p>Convert an LV into a thin LV in the specified thin pool. The existing LV is used as an external read-only origin for the new thin LV. <br/> <b>lvconvert --type thin --thinpool vg/tpool1 vg/lvol1</b></p>
<p>Convert an LV into a thin LV in the specified thin pool. The existing LV is used as an external read-only origin for the new thin LV, and is renamed &quot;external&quot;. <br/> <b>lvconvert --type thin --thinpool vg/tpool1</b></p>
<p><b>--originname external vg/lvol1</b></p>
<p>Convert an LV to a cache pool LV using another specified LV for cache pool metadata. <br/> <b>lvconvert --type cache-pool --poolmetadata vg/poolmeta1 vg/lvol1</b></p>
<p>Convert an LV to a cache LV using the specified cache pool and chunk size. <br/> <b>lvconvert --type cache --cachepool vg/cpool1 -c 128 vg/lvol1</b></p>
<p>Detach and keep the cache pool from a cache LV. <br/> <b>lvconvert --splitcache vg/lvol1</b></p>
<p>Detach and remove the cache pool from a cache LV. <br/> <b>lvconvert --uncache vg/lvol1</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8), <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5), <b><a href="/docs/linux/man/8-lvmconfig/">lvmconfig</a></b>(8), <b>lvmdevices</b>(8),</p>
<p><b><a href="/docs/linux/man/8-pvchange/">pvchange</a></b>(8), <b><a href="/docs/linux/man/8-pvck/">pvck</a></b>(8), <b><a href="/docs/linux/man/8-pvcreate/">pvcreate</a></b>(8), <b><a href="/docs/linux/man/8-pvdisplay/">pvdisplay</a></b>(8), <b><a href="/docs/linux/man/8-pvmove/">pvmove</a></b>(8), <b><a href="/docs/linux/man/8-pvremove/">pvremove</a></b>(8), <b><a href="/docs/linux/man/8-pvresize/">pvresize</a></b>(8), <b><a href="/docs/linux/man/8-pvs/">pvs</a></b>(8), <b><a href="/docs/linux/man/8-pvscan/">pvscan</a></b>(8),</p>
<p><b><a href="/docs/linux/man/8-vgcfgbackup/">vgcfgbackup</a></b>(8), <b><a href="/docs/linux/man/8-vgcfgrestore/">vgcfgrestore</a></b>(8), <b><a href="/docs/linux/man/8-vgchange/">vgchange</a></b>(8), <b><a href="/docs/linux/man/8-vgck/">vgck</a></b>(8), <b><a href="/docs/linux/man/8-vgcreate/">vgcreate</a></b>(8), <b><a href="/docs/linux/man/8-vgconvert/">vgconvert</a></b>(8), <b><a href="/docs/linux/man/8-vgdisplay/">vgdisplay</a></b>(8), <b><a href="/docs/linux/man/8-vgexport/">vgexport</a></b>(8), <b><a href="/docs/linux/man/8-vgextend/">vgextend</a></b>(8), <b><a href="/docs/linux/man/8-vgimport/">vgimport</a></b>(8), <b><a href="/docs/linux/man/8-vgimportclone/">vgimportclone</a></b>(8), <b>vgimportdevices</b>(8), <b><a href="/docs/linux/man/8-vgmerge/">vgmerge</a></b>(8), <b><a href="/docs/linux/man/8-vgmknodes/">vgmknodes</a></b>(8), <b><a href="/docs/linux/man/8-vgreduce/">vgreduce</a></b>(8), <b><a href="/docs/linux/man/8-vgremove/">vgremove</a></b>(8), <b><a href="/docs/linux/man/8-vgrename/">vgrename</a></b>(8), <b><a href="/docs/linux/man/8-vgs/">vgs</a></b>(8), <b><a href="/docs/linux/man/8-vgscan/">vgscan</a></b>(8), <b><a href="/docs/linux/man/8-vgsplit/">vgsplit</a></b>(8),</p>
<p><b><a href="/docs/linux/man/8-lvcreate/">lvcreate</a></b>(8), <b><a href="/docs/linux/man/8-lvchange/">lvchange</a></b>(8), <b><a href="/docs/linux/man/8-lvconvert/">lvconvert</a></b>(8), <b><a href="/docs/linux/man/8-lvdisplay/">lvdisplay</a></b>(8), <b><a href="/docs/linux/man/8-lvextend/">lvextend</a></b>(8), <b><a href="/docs/linux/man/8-lvreduce/">lvreduce</a></b>(8), <b><a href="/docs/linux/man/8-lvremove/">lvremove</a></b>(8), <b><a href="/docs/linux/man/8-lvrename/">lvrename</a></b>(8), <b><a href="/docs/linux/man/8-lvresize/">lvresize</a></b>(8), <b><a href="/docs/linux/man/8-lvs/">lvs</a></b>(8), <b><a href="/docs/linux/man/8-lvscan/">lvscan</a></b>(8),</p>
<p><b><a href="/docs/linux/man/8-lvm-fullreport/">lvm-fullreport</a></b>(8), <b><a href="/docs/linux/man/8-lvm-lvpoll/">lvm-lvpoll</a></b>(8), <b><a href="/docs/linux/man/8-blkdeactivate/">blkdeactivate</a></b>(8), <b><a href="/docs/linux/man/8-lvmdump/">lvmdump</a></b>(8),</p>
<p><b><a href="/docs/linux/man/8-dmeventd/">dmeventd</a></b>(8), <b><a href="/docs/linux/man/8-lvmpolld/">lvmpolld</a></b>(8), <b><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a></b>(8), <b><a href="/docs/linux/man/8-lvmlockctl/">lvmlockctl</a></b>(8), <b><a href="/docs/linux/man/8-cmirrord/">cmirrord</a></b>(8), <b>lvmdbusd</b>(8), <b><a href="/docs/linux/man/8-fsadm/">fsadm</a></b>(8),</p>
<p><b><a href="/docs/linux/man/7-lvmsystemid/">lvmsystemid</a></b>(7), <b><a href="/docs/linux/man/7-lvmreport/">lvmreport</a></b>(7), <b><a href="/docs/linux/man/7-lvmcache/">lvmcache</a></b>(7), <b><a href="/docs/linux/man/7-lvmraid/">lvmraid</a></b>(7), <b><a href="/docs/linux/man/7-lvmthin/">lvmthin</a></b>(7), <b><a href="/docs/linux/man/7-lvmvdo/">lvmvdo</a></b>(7), <b>lvmautoactivation</b>(7)</p>
