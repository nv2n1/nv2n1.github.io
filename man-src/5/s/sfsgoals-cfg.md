---
title: "sfsgoals.cfg(5)"
name: "sfsgoals-cfg"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sfsgoals-cfg/"
description: "sfsgoals.cfg – replication goals configuration file"
---

<p>sfsgoals.cfg – replication goals configuration file</p> <h2>DESCRIPTION</h2>
<p>The file <b>sfsgoals.cfg</b> contains definitions of the replication goals.</p> <h2>SYNTAX</h2>
<p>Syntax is:</p>
<p><i>id</i> <i>name</i> : $<i>type</i> { <i>label</i> ... }</p>
<p><i>id</i> <i>name</i> : <i>label</i> ...</p>
<p>The <b>#</b> character starts comments.</p> <h2>DETAILS</h2>
<p>There are 40 replication goals, with <i>ids</i> between 1 and 40, inclusive. Each file stored on the filesystem refers to some goal id and is replicated according to the goal currently associated with this id.</p>
<p>By default, first five goals are defined: goal 1 means one copy on any chunkserver, goal 2 means two copies on any two chunkservers and so on, until 5 - which is the maximal default number of copies. The purpose of sfsgoals.cfg is to override this behavior, when desired. The file is a list of goal definitions, each consisting of <i>id</i>, <i>name</i> and a list of <i>labels</i>. The maximal length of this list is 40 labels.</p>
<p><i>id</i> indicates the goal id to be redefined. If some files are already assigned this goal id, their effective goal will change.</p>
<p><i>name</i> is a human readable name used by the user interface tools (sfssetgoal(1), sfsgetgoal(1)). <i>name</i> can consist of up to 32 alphanumeric characters: a-z, A-Z, 0-9, _.</p>
<p><i>type</i> specifies goal type - currently supported types are:</p>

<p>•<b>std</b> - for each file using this goal and for each label, the system will try to maintain a copy of the file on some chunkserver with this label.</p>

<p>•<b>ec</b>(K,M) - for each file using this goal, the system will split the file into K + M parts (K data parts and M parity). For reading, any K of the parts are necessary. If labels are specified, parts will be kept on chunkservers with these labels. Otherwise, default wildcard labels will be used. K can be in range from 2 to 32 and M from 1 to 32.</p>
<p>If the type is unspecified, it is assumed to be <b>std</b>.</p>
<p>The list of <i>labels</i> is a list of chunkserver labels as defined in sfschunkserver.cfg(5). <i>label</i> can consist of up to 32 alphanumeric characters: a-z, A-Z, 0-9, _.</p>
<p>One label may occur multiple times - in such case the system will create one copy per each occurrence. The special label _ means &quot;a copy on any chunkserver&quot;.</p>
<p>Note that changing the definition of a goal in sfsgoals.cfg affects all files which currently use given goal id.</p> <h2>EXAMPLES</h2>
<p>Some example goal definitions:</p>
<p>3 3 : _ _ _ # one of the default goals (three copies anywhere)</p>
<p>8 not_important_file : _ # only one copy</p>
<p>11 important_file : _ _</p>
<p>12 local_copy_on_mars : mars _ # at least one copy in the Martian datacenter</p>
<p>13 cached_on_ssd : ssd _</p>
<p>14 very_important_file : _ _ _ _</p>
<p>15 first_ec : $ec(3,1)</p>
<p>16 ec32_ssd : $ec(3,2) { ssd ssd ssd ssd ssd } # all parts on ssd</p>
<p>17 ec53_mixed : $ec(5,3) { hdd ssd hdd _ _ _ _ _ } # two parts on hdd and one part on ssd</p> <h2>SNAPSHOT FILES</h2>
<p>Snapshot shares data with the original file until the file receives modification and diverges from the snapshotted version. If some snapshot has different goal than its original file, any shared data are stored according to the goal with higher <i>id</i> of the two.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the GitHub repository <i></i> &lt;https://github.com/leil-io/saunafs&gt; as an issue.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2009 Gemius SA</p>
<p>Copyright 2013-2019 Skytechnology sp. z o.o.</p>
<p>Copyright 2023-2024 Leil Storage OÜ</p>
<p>SaunaFS is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 3.</p>
<p>SaunaFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with SaunaFS. If not, see <i></i> &lt;http://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p>sfsmaster.cfg(5)</p>
