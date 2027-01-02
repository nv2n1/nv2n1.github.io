---
title: "par2create(1)"
name: "par2create"
section: "1"
letter: "p"
url: "/docs/linux/man/1-par2create/"
description: "par2 – PAR 2.0 compatible file verification and repair tool."
---

<p>par2 – PAR 2.0 compatible file verification and repair tool.</p> <h2>SYNOPSIS</h2>
<p>par2 c|v|r [options] &lt;PAR2 file&gt; [files]</p><p>par2 c(reate) [options] &lt;PAR2 file&gt; [files] par2 v(erify) [options] &lt;PAR2 file&gt; [files] par2 r(epair) [options] &lt;PAR2 file&gt; [files]</p><p>Also: par2create [options] &lt;PAR2 file&gt; [files] par2verify [options] &lt;PAR2 file&gt; [files] par2repair [options] &lt;PAR2 file&gt; [files]</p><h2>DESCRIPTION</h2>
<p>par2cmdline is a program for creating and using PAR2 files to detect damage in data files and repair them if necessary. It can be used with any kind of file.</p> <h2>OPTIONS global</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show this help</dd> 
<dt><b>-V</b></dt> 
<dd>Show version</dd> 
<dt><b>-VV</b></dt> 
<dd>Show version and copyright</dd>
</dl> <h2>OPTIONS all uses</h2>
<dl> 
<dt><b>-a &lt;</b><i>file</i><b>&gt;</b></dt> 
<dd>Set the main PAR2 archive name; required on create, optional for verify and repair</dd> 
<dt><b>-B &lt;&quot; path &gt;</b></dt> 
<dd>Set the basepath to use as reference for the datafiles</dd> 
<dt><b>-v [-v]</b></dt> 
<dd>Be more verbose</dd> 
<dt><b>-q [-q]</b></dt> 
<dd>Be more quiet (<b>-q -q</b> gives silence)</dd> 
<dt><b>-m&lt;n&gt;</b></dt> 
<dd>Memory (in MB) to use (default is half of total physical memory)</dd> 
<dt><b>-t&lt;n&gt;</b></dt> 
<dd>Number of threads used for main processing (default auto-detected)</dd> 
<dt><b>-T&lt;n&gt;</b></dt> 
<dd>Number of files hashed in parallel (default 2)</dd> 
<dt><b>--</b></dt> 
<dd>Treat all following arguments as filenames</dd>
</dl> <h2>OPTIONS verify or repair</h2>
<dl> 
<dt><b>-p</b></dt> 
<dd>Purge backup files and par files on successful recovery or when no recovery is needed</dd> 
<dt><b>-O</b></dt> 
<dd>Rename-only mode (skip files that are not perfect matches, useful for quickly fixing renamed files)</dd> 
<dt><b>-N</b></dt> 
<dd>data skipping (find badly mispositioned data blocks)</dd> 
<dt><b>-S&lt;n&gt;</b></dt> 
<dd>Skip leaway (distance +/- from expected block position, default 64)</dd>
</dl> <h2>OPTIONS create</h2>
<dl> 
<dt><b>-b&lt;n&gt;</b></dt> 
<dd>Set the Block‐Count (default 2000 when neither -b nor -s is specified)</dd> 
<dt><b>-s&lt;n&gt;</b></dt> 
<dd>Set the Block‐Size (don't use both <b>-b</b> and <b>-s</b>)</dd> 
<dt><b>-r&lt;n&gt;</b></dt> 
<dd>Level of redundancy (percentage, default 5%)</dd> 
<dt><b>-r&lt;c&gt;&lt;n&gt;</b></dt> 
<dd>Redundancy target size, &lt;c&gt;=g(iga),m(ega),k(ilo) bytes</dd> 
<dt><b>-c&lt;n&gt;</b></dt> 
<dd>Recovery block count (don't use both <b>-r</b> and <b>-c</b>)</dd> 
<dt><b>-f&lt;n&gt;</b></dt> 
<dd>First Recovery‐Block‐Number (default 0)</dd> 
<dt><b>-u</b></dt> 
<dd>Uniform recovery file sizes (default is variable sizes)</dd> 
<dt><b>-l</b></dt> 
<dd>Limit size of recovery files (don't use both <b>-u</b> and <b>-l</b>)</dd> 
<dt><b>-n&lt;n&gt;</b></dt> 
<dd>Number of recovery files (max 31) (don't use both <b>-n</b> and <b>-l</b>)</dd> 
<dt><b>-R</b></dt> 
<dd>Recurse into subdirectories (only useful on create)</dd> 
<dt><b>@</b></dt> 
<dd>Process a listing of files specified in text (file) input</dd>
</dl> <h2>EXITCODES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>The process completed successfully</dd> 
<dt><b>1</b></dt> 
<dd>Repair is possible, there are sufficient recovery blocks</dd> 
<dt><b>2</b></dt> 
<dd>Repair is *NOT* possible, there are insufficient recovery blocks</dd> 
<dt><b>3</b></dt> 
<dd>The given combination of commandline flags is invalid</dd> 
<dt><b>4</b></dt> 
<dd>Insufficient critical data, probably your par files are corrupted</dd> 
<dt><b>5</b></dt> 
<dd>Repair was completed, but datafiles are still corrupted</dd> 
<dt><b>6</b></dt> 
<dd>Some file IO error while accessing it</dd> 
<dt><b>7</b></dt> 
<dd>An internal logic error occurred</dd> 
<dt><b>8</b></dt> 
<dd>Out of memory or other memory error</dd>
</dl> <h2>EXAMPLES</h2>
<p>With PAR 2.0 you can create PAR2 recovery files for as few as 1 or as many as 32768 files. If you wanted to create PAR1 recovery files for a single file you are forced to split the file into multiple parts and RAR is frequently used for this purpose. You do NOT need to split files with PAR 2.0.</p>
<p>To create PAR 2 recovery files for a single data file (e.g. one called test.mpg), you can use the following command:</p>
<p> <br/> par2 create test.mpg</p>
<p>If test.mpg is an 800 MB file, then this will create a total of 8 PAR2 files with the following filenames (taking roughly 6 minutes on a PC with a 1500MHz CPU):</p>
<p> <br/> test.mpg.par2 	 - This is an index file for verification only <br/> test.mpg.vol00+01.par2 - Recovery file with 1 recovery block <br/> test.mpg.vol01+02.par2 - Recovery file with 2 recovery blocks <br/> test.mpg.vol03+04.par2 - Recovery file with 4 recovery blocks <br/> test.mpg.vol07+08.par2 - Recovery file with 8 recovery blocks <br/> test.mpg.vol15+16.par2 - Recovery file with 16 recovery blocks <br/> test.mpg.vol31+32.par2 - Recovery file with 32 recovery blocks <br/> test.mpg.vol63+37.par2 - Recovery file with 37 recovery blocks</p>
<p>The test.mpg.par2 file is 39 KB in size and the other files vary in size from 443 KB to 15 MB. These par2 files will enable the recovery of up to 100 errors totalling 40 MB of lost or damaged data from the original test.mpg file when it and the par2 files are posted on UseNet. When posting on UseNet it is recommended that you use the &quot;-s&quot; option to set a blocksize that is equal to the Article size that you will use to post the data file. If you wanted to post the test.mpg file using an article size of 300 KB then the command you would type is:</p>
<p> <br/> par2 create -s307200 test.mpg</p>
<p>This will create 9 PAR2 files instead of 8, and they will be capable of correcting up to 134 errors totalling 40 MB. It will take roughly 8 minutes to create the recovery files this time. In both of these two examples, the total quantity of recovery data created was 40 MB (which is 5% of 800 MB). If you wish to create a greater or lesser quantity of recovery data, you can use the &quot;-r&quot; option. To create 10% recovery data instead of the default of 5% and also to use a block size of 300 KB, you would use the following command:</p>
<p> <br/> par2 create -s307200 -r10 test.mpg</p>
<p>This would also create 9 PAR2 files, but they would be able to correct up to 269 errors totalling 80 MB. Since twice as much recovery data is created, it will take about 16 minutes to do so with a 1500MHz CPU. The &quot;-u&quot; and &quot;-n&quot; options can be used to control exactly how many recovery files are created and how the recovery blocks are distributed amongst them. They do not affect the total quantity of recovery data created. The &quot;-f&quot; option is used when you create additional recovery data. e.g. If you have already created 10% and want another 5% then you might use the following command:</p>
<p> <br/> par2 create -s307200 -r5 -f300 test.mpg</p>
<p>This specifies the same block size (which is a requirement for additional recovery files), 5% recovery data, and a first block number of 300.</p>
<p>The &quot;-m&quot; option controls how much memory par2 uses. It defaults to half of total physical memory unless you override it.</p>
<p>CREATING PAR2 FILES FOR MULTIPLE DATA FILES</p>
<p>When creating PAR2 recovery files form multiple data files, you must specify the base filename to use for the par2 files and the names of all of the data files. If test.mpg had been split into multiple RAR files, then you could use:</p>
<p> <br/> par2 create test.mpg.rar.par2 test.mpg.part*.rar</p>
<p>The files filename &quot;test.mpg.rar.par2&quot; says what you want the par2 files to be called and &quot;test.mpg.part*.rar&quot; should select all of the RAR files.</p>
<p>With &quot;-R&quot; you can also create recovery files for a multi layered tree structure.</p>
<p> <br/> . <br/> ├── aaaa-test.data <br/> ├── subdir1 <br/> │   └── test-0.data <br/> ├── subdir2 <br/> │   ├── test-1.data <br/> │   ├── test-2.data <br/> │   ├── test-3.data <br/> │   ├── test-4.data <br/> │   ├── test-5.data <br/> │   ├── test-6.data <br/> │   ├── test-7.data <br/> │   ├── test-8.data <br/> │   └── test-9.data <br/> └── test-a.data</p>
<p> <br/> par2 create -R recovery.par2 *</p>
<p>Will result in:</p>
<p> <br/> . <br/> ├── aaaa-test.data <br/> ├── recovery.par2 <br/> ├── recovery.vol000+01.par2 <br/> ├── recovery.vol001+02.par2 <br/> ├── recovery.vol003+04.par2 <br/> ├── recovery.vol007+08.par2 <br/> ├── recovery.vol015+16.par2 <br/> ├── recovery.vol031+32.par2 <br/> ├── recovery.vol063+37.par2 <br/> ├── subdir1 <br/> │   └── test-0.data <br/> ├── subdir2 <br/> │   ├── test-1.data <br/> │   ├── test-2.data <br/> │   ├── test-3.data <br/> │   ├── test-4.data <br/> │   ├── test-5.data <br/> │   ├── test-6.data <br/> │   ├── test-7.data <br/> │   ├── test-8.data <br/> │   └── test-9.data <br/> └── test-a.data</p>
<p>WARNING: Be wary of wildcard shell expansion. Once you pass in more than one unnamed argument the first one will be used as the par2 files name and not be covered by those.</p>
<p>VERIFYING AND REPAIRING</p>
<p>When using par2 recovery files to verify or repair the data files from which they were created, you only need to specify the filename of one of the par2 files to par2. For example:</p>
<p> <br/> par2 verify test.mpg.par2</p>
<p>This tells par2 to use the information in test.mpg.par2 to verify the data files. Par2 will automatically search for the other par2 files that were created and use the information they contain to determine the filenames of the original data files and then to verify them. If all of the data files are ok, then par2 will report that repair will not be required. If any of the data files are missing or damaged, par2 will report the details of what it has found. If the recovery files contain enough recovery blocks to repair the damage, you will be told that repair is possible. Otherwise you will be told exactly how many recovery blocks will be required in order to repair. To carry out a repair use the following command:</p>
<p> <br/> par2 repair test.mpg.par2</p>
<p>This tells par2 to verify and if possible repair any damaged or missing files. If a repair is carried out, then each file which is repaired will be re-verified to confirm that the repair was successful.</p>
<p>MISSNAMED AND INCOMPLETE DATA FILES</p>
<p>If any of the recovery files or data files have the wrong filename, then par2 will not automatically find and scan them. To have par2 scan such files, you must include them on the command line when attempting to verify or repair; e.g.:</p>
<p> <br/> par2 r test.mpg.par2 other.mpg</p>
<p>This tells par2 to scan the file called other.mpg to see if it contains any data belonging to the original data files. If one of the extra files specified in this way is an exact match for a data file, then the repair process will rename the file so that it has the correct filename. Because par2 is designed to be able to find good data within a damaged file, it can do the same with incomplete files downloaded from UseNet. If some of the articles for a file are missing, you should still download the file and save it to disk for par2 to scan. If you do this then you may find that you can carry out a repair in a situation where you would not otherwise have sufficient recovery data. You can have par2 scan all files that are in the current directory using a command such as:</p>
<p> <br/> par2 r test.mpg.par2 *</p>
<p>RENAME-ONLY MODE</p>
<p>If you have accidentally renamed many files that are protected by PAR2 files, you can use the rename-only mode to quickly identify and fix them. In rename-only mode, par2 will skip files that are not perfect matches (i.e., files that are damaged or have mismatched blocks), which provides a massive speedup when dealing with many renamed files.</p>
<p>For example, if you have files that were accidentally renamed:</p>
<p> <br/> mv file1.dat renamed_a.dat <br/> mv file2.dat renamed_b.dat <br/> mv file3.dat renamed_c.dat</p>
<p>You can quickly fix them with:</p>
<p> <br/> par2 r -O recovery.par2 renamed_*.dat</p>
<p>Par2 will scan only the first block of each file to determine if it's a perfect match. If it is, the file will be renamed back to its original name. If it's not a perfect match (e.g., the file is damaged), it will be skipped immediately without scanning the entire file.</p>
<p>This is particularly useful when you have hundreds of gigabytes of renamed files protected by multiple PAR2 sets, as it avoids the slow block-by-block scanning that would otherwise be required.</p>

<p>WHAT TO DO WHEN YOU ARE TOLD YOU NEED MORE RECOVERY BLOCKS</p>
<p>If par2 determines that any of the data files are damaged or missing and finds that there is insufficient recovery data to effect a repair, you will be told that you need a certain number of recovery blocks. You can obtain these by downloading additional recovery files. In order to make things easy, par2 files have filenames that tell you exactly how many recovery blocks each one contains. Assuming that the following command was used to create recovery data:</p>
<p> <br/> par2 c -b1000 -r5 test.mpg</p>
<p>Then the recovery files that are created would be called:</p>
<p> <br/> test.mpg.par2 <br/> test.mpg.vol00+01.par2 <br/> test.mpg.vol01+02.par2 <br/> test.mpg.vol03+04.par2 <br/> test.mpg.vol07+08.par2 <br/> test.mpg.vol15+16.par2 <br/> test.mpg.vol31+19.par2</p>
<p>The first file in this list does not contain any recovery data, it only contains information sufficient to verify the data files. Each of the other files contains a different number of recovery blocks. The number after the '+' sign is the number of recovery blocks and the number preceding the '+' sign is the block number of the first recovery block in that file. If par2 told you that you needed 10 recovery blocks, then you would need &quot;test.mpg.vol01+02.par2&quot; and &quot;test.mpg.vol07+08.par&quot;. You might of course choose to fetch &quot;test.mpg.vol15+16.par2&quot; instead (in which case you would have an extra 6 recovery blocks which would not be used for the repair).</p>
<p>HASHING</p>
<p>Hashing portion (file verification and creation stages) of the code can't be parallelized without processing multiple files simultaneously. The 2 file/thread default is a good choice for HDDs, using more threads can result in worse performance. Four or more threads can be used for better performance with SSDs.</p>
 <h2>AUTHORS</h2>
<p>Peter Brian Clements &lt;peterbclements@users.sourceforge.net&gt; <br/> Marcel Partap &lt;mpartap@gmx.net&gt; <br/> Ike Devolder &lt;ike.devolder@gmail.com&gt; <br/> Jussi Kansanen &lt;jussi.kansanen@gmail.com&gt;</p>
