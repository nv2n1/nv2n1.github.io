---
title: "gifti_tool(1)"
name: "gifti_tool"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gifti_tool/"
description: "gifti_tool – gifti_tool - create, display, modify or compare GIFTI datasets"
---

<p>gifti_tool – gifti_tool - create, display, modify or compare GIFTI datasets</p> <h2>DESCRIPTION</h2>
<p><b>------------------------------------------------------------</b> gifti_tool - create, display, modify or compare GIFTI datasets</p>
<dl> 
 
<dd>general examples:</dd>
</dl>
<dl> 
<dt>1. read in a GIFTI dataset (set verbose level?</dt> 
<dd>show GIFTI dataset?)</dd>
<dd>gifti_tool <b>-infile</b> dset.gii gifti_tool <b>-infile</b> dset.gii <b>-verb</b> 3 gifti_tool <b>-infile</b> dset.gii <b>-show_gifti</b></dd> 
 
<dd>2. copy a GIFTI dataset</dd> 
 
<dd>a. create a simple copy, and check for differences</dd> 
 
<dd>gifti_tool <b>-infile</b> dset.gii <b>-write_gifti</b> copy.gii diff dset.gii copy.gii</dd> 
 
<dd>b. copy only 3 DataArray indices: 4, 0, 5</dd></dl>
<dl> 
<dt>gifti_tool <b>-infile</b> time_series.gii <b>-write_gifti</b> ts3.gii</dt> 
<dd>\</dd>
<dd><b>-read_DAs</b> 4 0 5</dd> 
 
<dd>OR</dd></dl>
<dl> 
<dt>gifti_tool <b>-infile</b> time_series.gii'[4,0,5]'</dt> 
<dd>\</dd>
<dd><b>-write_gifti</b> ts3.gii</dd> 
 
<dd>3. write datasets in other formats</dd> 
 
<dd>a. FreeSurfer-style .asc surface dataset</dd> 
 
<dd>gifti_tool <b>-infile</b> pial.gii <b>-write_asc</b> pial.asc</dd> 
 
<dd>b. .1D time series surface dataset</dd> 
 
<dd>gifti_tool <b>-infile</b> time_series.gii <b>-write_1D</b> ts.1D</dd> 
 
<dd>4. create a new gifti dataset from nothing, where</dd> 
 
<dd>a. - the dataset has 3 DataArray elements</dd> 
 
<dd>- the data will be of type 'short' (NIFTI_TYPE_INT16) - the intent codes will reflect a t-test - the data will be 2-dimensional (per DataArray), 5 by 2 shorts - memory will be allocated for the data (a modification option) - the result will be written to created.gii</dd></dl>
<dl> 
<dt>gifti_tool <b>-new_dset</b></dt> 
<dd>\</dd> 
<dt><b>-new_numDA</b> 3 <b>-new_dtype</b> NIFTI_TYPE_INT16 \</dt> 
<dd><b>-new_intent</b> NIFTI_INTENT_TTEST \ <b>-new_ndim</b> 2 <b>-new_dims</b> 5 2 0 0 0 0 \ <b>-mod_add_data</b> <b>-write_gifti</b> created.gii</dd>
<dd>b. - the dataset has 12 DataArray elements (40 floats each)</dd> 
 
<dd>- the data is partitioned over 2 files (so 6*40 floats in each)</dd></dl>
<dl> 
<dt>** Note: since dataset creation does not add data (without</dt> 
<dd><b>-mod_add_data</b>), this operation will not create or try to overwrite the external datafiles.</dd> 
<dt>gifti_tool <b>-new_dset</b> <b>-new_numDA</b> 12</dt> 
<dd>\</dd> 
<dt><b>-new_ndim</b> 1 <b>-new_dims</b> 40 0 0 0 0 0</dt> 
<dd>\</dd> 
<dt><b>-set_extern_filelist</b> ext1.bin ext2.bin</dt> 
<dd>\</dd>
<dd><b>-write_gifti</b> points_to_extern.gii</dd> 
 
<dd>5. modify a gifti dataset</dd> 
 
<dd>a. apply various modifications at the GIFTI level and to all DAs</dd> 
 
<dd>- set the Version attribute at the GIFTI level - set 'Date' as GIFTI MetaData, with value of today's date - set 'Description' as GIFTI MetaData, with some value - set all DA Intent attributes to be an F-test - set 'Name' as an attribute of all DAs, with some value - read created.gii, and write to first_mod.gii</dd></dl>
<dl> 
<dt>gifti_tool <b>-mod_gim_atr</b> Version 1.0</dt> 
<dd>\</dd> 
<dt><b>-mod_gim_meta</b> Date &quot;`date`&quot;</dt> 
<dd>\</dd> 
<dt><b>-mod_gim_meta</b> Description 'modified surface'</dt> 
<dd>\</dd> 
<dt><b>-mod_DA_atr</b> Intent NIFTI_INTENT_FTEST</dt> 
<dd>\</dd> 
<dt><b>-mod_DA_meta</b> Name 'same name for all DAs'</dt> 
<dd>\</dd>
<dd><b>-infile</b> created.gii <b>-write_gifti</b> first_mod.gii</dd> 
 
<dd>b. modify the 'Name' attribute is DA index #42 only</dd></dl>
<dl> 
<dt>gifti_tool <b>-mod_DA_meta</b> Name 'data from pickle #42'</dt> 
<dd>\</dd> 
<dt><b>-mod_DAs</b> 42</dt> 
<dd>\</dd>
<dd><b>-infile</b> stats.gii <b>-write_gifti</b> mod_stats.gii</dd> 
 
<dd>c. set the data to point to a single external data file, without</dd> 
 
<dd>overwriting the external file on write (so use <b>-no_data</b>), and where the DataArrays will point to sequential partitions of the file</dd></dl>
<dl> 
<dt>gifti_tool <b>-infiles</b> created.gii <b>-no_data</b></dt> 
<dd>\</dd> 
<dt><b>-set_extern_filelist</b> ex_data.bin</dt> 
<dd>\</dd>
<dd><b>-write_gifti</b> extern.gii</dd> 
 
<dd>d. convert a POINTSET/TRIANGLE Base64 format dataset to one where</dd> 
 
<dd>to one where the data is external (raw binary):</dd></dl>
<dl> 
<dt>gifti_tool <b>-infiles</b> inflated.gii</dt> 
<dd>\</dd> 
<dt><b>-set_extern_filelist</b> points.data tri.data \</dt> 
<dd><b>-write_gifti</b> inflated.external.gii</dd>
<dd>e. convert a 5 run time series dataset from internal Base64 format</dd> 
 
<dd>to one where the data is external (raw binary):</dd> 
 
<dd>as one external file:</dd></dl>
<dl> 
<dt>gifti_tool <b>-infiles</b> epi.5runs.gii</dt> 
<dd>\</dd> 
<dt><b>-set_extern_filelist</b> data.5runs.bin</dt> 
<dd>\</dd>
<dd><b>-write_gifti</b> epi.ext.5runs.gii</dd> 
 
<dd>as 5 external files (1 per run):</dd></dl>
<dl> 
<dt>gifti_tool <b>-infiles</b> epi.5runs.gii</dt> 
<dd>\</dd>
<dd><b>-set_extern_filelist</b> data.5runs.r{1,2,3,4,5}.bin \ <b>-write_gifti</b> epi.ext.5runs.gii</dd> 
 
<dd>f. convert the previous external dataset back to internal form</dd> 
 
<dd>(i.e. it should be the same as epi.5runs.gii)</dd></dl>
<dl> 
<dt>gifti_tool <b>-infiles</b> epi.ext.5runs.gii</dt> 
<dd>\</dd> 
<dt><b>-encoding</b> BASE64</dt> 
<dd>\</dd>
<dd><b>-write_gifti</b> epi.int.5runs.gii</dd> 
 
<dd>6. compare 2 gifti datasets</dd> 
 
<dd>a. compare GIFTI structures, compare data, and report all diffs</dd></dl>
<dl> 
<dt>gifti_tool <b>-compare_gifti</b> <b>-compare_data</b> <b>-compare_verb</b> 3 \</dt> 
<dd><b>-infiles</b> created.gii first_mod.gii</dd>
<dd>b. report approximate comparison: focusing on data, but allowing</dd> 
 
<dd>for small, fractional differences varying per datatype</dd></dl>
<dl> 
<dt>gifti_tool <b>-approx_gifti</b> <b>-compare_verb</b> 3 \</dt> 
<dd><b>-infiles</b> created.gii first_mod.gii</dd>
<dd>7. copy MetaData from one dataset to another</dd> 
 
<dd>(any old Value will be replaced if the Name already exists)</dd> 
 
<dd>- copy every (ALL) MetaData element at the GIFTI level - copy MetaData named 'Label' per DataArray element - only apply DataArray copies to indices 0, 3 and 6 - first input file is the source, second is the destination - write the modified 'destination.gii' dataset to meta_copy.gii</dd></dl>
<dl> 
<dt>gifti_tool <b>-copy_gifti_meta</b> ALL</dt> 
<dd>\</dd> 
<dt><b>-copy_DA_meta</b> Label</dt> 
<dd>\</dd> 
<dt><b>-DA_index_list</b> 0 3 6</dt> 
<dd>\</dd> 
<dt><b>-infiles</b> source.gii destination.gii</dt> 
<dd>\</dd>
<dd><b>-write_gifti</b> meta_copy.gii</dd></dl>
<p><b>----------------------------------------------------------------------</b></p>
<dl> 
 
<dd>(all warranties are void in Montana, and after 4 pm on Tuesdays)</dd>
</dl>
<p><b>----------------------------------------------------------------------</b></p>
<dl> 
 
<dd>informational options:</dd>
</dl>
<dl> 
<dt><b>-help</b></dt> 
<dd>: display this help</dd> 
<dt><b>-hist</b></dt> 
<dd>: display the modification history of gifti_tool</dd> 
<dt><b>-ver</b></dt> 
<dd>: display the gifti_tool version</dd> 
<dt><b>-gifti_hist</b></dt> 
<dd>: display thd modification history of gifticlib</dd> 
<dt><b>-gifti_ver</b></dt> 
<dd>: display gifticlib version</dd> 
<dt><b>-gifti_dtd_url</b></dt> 
<dd>: display the gifti DTD URL</dd> 
<dt><b>-gifti_zlib</b></dt> 
<dd>: display whether the zlib is linked in library</dd>
</dl>
<p><b>----------------------------------------</b></p>
<dl> 
 
<dd>general/input options</dd>
</dl>
<dl> 
<dt><b>-b64_check</b></dt> 
<dd>TYPE : set method for checking base64 errors</dd>
<dd>e.g. <b>-b64_check</b> COUNT</dd> 
 
<dd>This option sets the preference for how to deal with errors in Base64 encoded data (whether compressed or not). The default is SKIPnCOUNT, which skips any illegal characters, and reports a count of the number found.</dd></dl>
<dl> 
<dt>TYPE = NONE</dt> 
<dd>: no checks - assume all is well</dd> 
<dt>TYPE = DETECT</dt> 
<dd>: report whether errors were found</dd> 
<dt>TYPE = COUNT</dt> 
<dd>: count the number of bad chars</dd> 
<dt>TYPE = SKIP</dt> 
<dd>: ignore any bad characters</dd>
<dd>TYPE = SKIPnCOUNT : ignore but count bad characters</dd> 
 
<dd>This default adds perhaps 10% to the reading time.</dd></dl>
<dl> 
<dt><b>-buf_size</b></dt> 
<dd>SIZE : set the buffer size (given to expat library)</dd>
<dd>e.g. <b>-buf_size</b> 1024</dd></dl>
<p><b>-DA_index_list</b> I0 I1 ... : specify a list of DataArray indices</p>
<dl> 
 
<dd>e.g. <b>-DA_index_list</b> 0 e.g. <b>-DA_index_list</b> 0 17 19</dd> 
 
<dd>This option is used to specify a list of DataArray indices for use via some other option (such as <b>-copy_DA_meta</b>).</dd> 
 
<dd>Each DataArray element corresponding to one of the given indices will have the appropriate action applied, such as copying a given MetaData element from the source dataset to the destination dataset.</dd> 
 
<dd>Note that this differs from <b>-read_DAs</b>, which specifies which DataArray elements to even read in. Both options could be used in the same command, such as if one wanted to copy the 'Name' MetaData from index 17 of a source dataset into the MetaData of the first DataArray in a dataset with only two DataArray elements.</dd>
</dl>
<dl> 
<dt>e.g. gifti_tool <b>-infiles</b> source.gii dest.gii</dt> 
<dd>\</dd> 
<dt><b>-write_gifti</b> new_dest.gii</dt> 
<dd>\</dd> 
<dt><b>-copy_DA_meta</b> Name</dt> 
<dd>\</dd> 
<dt><b>-read_DAs</b> 17 17</dt> 
<dd>\</dd>
<dd><b>-DA_index_list</b> 0</dd> 
 
<dd>Note that DA_index_list applies to the indices _after_ the datasets are read in.</dd></dl>
<dl> 
<dt><b>-gifti_test</b></dt> 
<dd>: test whether each gifti dataset is valid</dd>
<dd>This performs a consistency check on each input GIFTI dataset. Lists and dimensions must be consistent.</dd></dl>
<dl> 
<dt><b>-infile</b></dt> 
<dd>INPUT : specify one or more GIFTI datasets as input</dd>
<dd>e.g. <b>-input</b> pial.gii e.g. <b>-input</b> run1.gii run2.gii e.g. <b>-input</b> MAKE_IM (create a new image) e.g. <b>-input</b> run1.gii'[3,4,5]' (read DAs 3,4,5 ) e.g. <b>-input</b> run1.gii'[0..16(2)]' (read evens from 0 to 16) e.g. <b>-input</b> run1.gii'[4..$]' (read all but 0..3)</dd></dl>
<dl> 
<dt>There are 2 special ways to specify input.</dt> 
<dd>One is via the</dd> 
<dt>name 'MAKE_IM'.</dt> 
<dd>That 'input' filename tell gifti_tool to</dd>
<dd>create a new dataset, applying any '-new_*' options to it.</dd> 
 
<dd>(refer to options: <b>-new_</b>*)</dd> 
 
<dd>The other special way is to specify which DataArray elements should be read in, using AFNI-style syntax within '[]'. The quotes prevent the shell from interpreting the brackets.</dd> 
 
<dd>DataArray indices are zero-based.</dd> 
 
<dd>The list of DAs can be comma-delimited, and can use '..' or '-' to specify a range, and a value in parentheses to be used as a step. The '$' character means the last index (numDA-1).</dd></dl>
<dl> 
<dt><b>-no_data</b></dt> 
<dd>: do not read in data</dd>
<dd>This option means not to read in the Data element in any DataArray, akin to reading only the header.</dd></dl>
<dl> 
<dt><b>-no_updates</b></dt> 
<dd>: do not allow the library to modify metadata</dd>
<dd>By default, the library may update some metadata fields, such as 'gifticlib-version'. The <b>-no_updates</b> option will prevent that operation.</dd></dl>
<dl> 
<dt><b>-read_DAs</b> s0 ...</dt> 
<dd>: read DataArray list indices s0,... from input</dd>
<dd>e.g. <b>-read_DAs</b> 0 4 3 3 8 e.g. <b>-input</b> run1.gii <b>-read_DAs</b> 0 2 4 6 8 e.g. <b>-input</b> run1.gii'[0..8(2)]' (same effect)</dd></dl>
<dl> 
<dt>Specify a list of DataArray indices to read.</dt> 
<dd>This is a</dd>
<dd>simplified form of using brackets '[]' with <b>-input</b> names.</dd></dl>
<dl> 
<dt><b>-show_gifti</b></dt> 
<dd>: show final gifti image</dd>
<dd>Display all of the dataset information on the screen (sans data). This includes meta data and all DataArray elements.</dd></dl>
<dl> 
<dt><b>-verb</b></dt> 
<dd>VERB : set verbose level (default: 1)</dd>
<dd>e.g. <b>-verb</b> 2</dd></dl>
<dl> 
<dt>Print extra information to the screen.</dt> 
<dd>The VERB level can</dd>
<dd>be from 0 to 8, currently.</dd> 
 
<dd>Level 0 is considered 'quiet' mode, and should only report serious errors. Level 1 is the default.</dd></dl>
<p><b>----------------------------------------</b></p>
<dl> 
 
<dd>output options</dd>
</dl>
<dl> 
<dt><b>-encoding</b></dt> 
<dd>TYPE : set the data encoding for any output file</dd>
<dd>e.g. <b>-encoding</b> BASE64GZIP</dd></dl>
<dl> 
<dt>TYPE = ASCII</dt> 
<dd>: ASCII encoding</dd> 
<dt>TYPE = BASE64</dt> 
<dd>: base64 binary</dd>
<dd>TYPE = BASE64GZIP : base64 compressed binary</dd> 
 
<dd>This operation can also be performed via <b>-mod_DA_atr</b>: e.g. <b>-mod_DA_atr</b> Encoding BASE64GZIP</dd></dl>
<p><b>-set_extern_filelist</b> F1 F2 ... : store data in external files</p>
<dl> 
 
<dd>e.g. <b>-set_extern_filelist</b> run.1.data run.2.data run.3.data e.g. <b>-set_extern_filelist</b> runs.all.data e.g. <b>-set_extern_filelist</b> points.data triangles.data</dd> 
 
<dd>Data is normally stored within the XML file as numerical text or Base64 encoded raw or compressed data.</dd> 
 
<dd>With use of this option, users can set to have data stored in external binary files (neither encoded nor compressed) upon a write operation.</dd> 
 
<dd>External file storage is subject to a couple of restrictions:</dd> 
 
<dd>- GIFTI requires that they are in the same directory</dd> 
 
<dd>- the library allows multiple DataArrays per file, but each</dd> 
 
<dd>DataArray within the same file must have the same size (this is a gifticlib limit, not a GIFTI limit)</dd> 
 
<dd>OK : equal data in 1 file OK : equal data in k files, numDA is multiple of k BAD: equal data in k files, numDA is NOT multiple of k OK : points/triangles in 2 files BAD: points/triangles in 1 file (sizes differ)</dd> 
 
<dd>The most basic use of this option is to convert data from internal to external. See examples 5d and 5e.</dd> 
 
<dd>Note that one can also create a GIFTI dataset out of nothing and use this option to point to existing external data files. This would help conversion from other dataset formats. See example 5c.</dd> 
 
<dd>Note that one can convert from an external data format to internal just by modifying the <b>-encoding</b>. See example 5f.</dd>
</dl>
<dl> 
<dt><b>-write_1D</b></dt> 
<dd>DSET : write out data to AFNI style 1D file</dd>
<dd>e.g. <b>-write_1D</b> stats.1D</dd></dl>
<dl> 
<dt>Currently, all DAs need to be of the same datatype.</dt> 
<dd>This</dd>
<dd>restriction could be lifted if there is interest.</dd></dl>
<dl> 
<dt><b>-write_asc</b></dt> 
<dd>DSET : write out geometry to FreeSurfer style ASC file</dd>
<dd>e.g. <b>-write_asc</b> pial.asc</dd> 
 
<dd>To write a surface file in FreeSurfer asc format, it must contain DataArray elements of intent NIFTI_INTENT_POINTSET and NIFTI_INTENT_TRIANGLE. The POINTSET data is written as node coordinates and the TRIANGLE data as triangles (node index triplets).</dd></dl>
<p><b>-write_gifti</b> DSET : write out dataset as gifti image</p>
<dl> 
 
<dd>e.g. <b>-write_gifti</b> new.pial.gii</dd>
</dl>
<dl> 
<dt><b>-zlevel</b></dt> 
<dd>LEVEL : set compression level (<b>-1</b> or 0..9)</dd> 
<dt>This option sets the compression level used by zlib.</dt> 
<dd>Some</dd>
<dd>LEVEL values are noteworthy:</dd></dl>
<dl> 
<dt><b>-1</b></dt> 
<dd>: specify to use the default of zlib (currently 6)</dd> 
<dt>0</dt> 
<dd>: no compression (but still needs a few extra bytes)</dd> 
<dt>1</dt> 
<dd>: fastest but weakest compression</dd> 
<dt>6</dt> 
<dd>: default (good speed/compression trade-off)</dd> 
<dt>9</dt> 
<dd>: slowest but strongest compression</dd>
</dl>
<p><b>----------------------------------------</b></p>
<dl> 
 
<dd>modification options</dd> 
 
<dd>These modification options will affect every DataArray element specified by the <b>-mod_DAs</b> option. If the option is not used, then ALL DataArray elements will be affected.</dd>
</dl>
<dl> 
<dt><b>-mod_add_data</b></dt> 
<dd>: add data to empty DataArray elements</dd> 
<dt>Allocate data in every DataArray element.</dt> 
<dd>Datasets can be</dd> 
<dt>created without any stored data.</dt> 
<dd>This will allocate data</dd>
<dd>and fill it with zeros of the given type.</dd></dl>
<dl> 
<dt><b>-mod_DA_atr</b></dt> 
<dd>NAME VALUE : set the NAME=VALUE attribute pair</dd>
<dd>e.g. <b>-mod_DA_atr</b> Intent NIFTI_INTENT_ZSCORE</dd> 
 
<dd>This option will set the DataArray attribute corresponding to NAME to the value, VALUE. Attribute name=value pairs are specified in the gifti DTD (see <b>-gifti_dtd_url</b>).</dd> 
 
<dd>One NAME=VALUE pair can be specified per <b>-mod_DA_atr</b> option. Multiple <b>-mod_DA_atr</b> options can be used.</dd></dl>
<p><b>-mod_DA_meta</b> NAME VALUE : set the NAME=VALUE pair in DA's MetaData</p>
<dl> 
 
<dd>e.g. <b>-mod_DA_meta</b> Description 'the best dataset, ever'</dd> 
 
<dd>Add a MetaData entry to each DataArray element for this NAME and VALUE. If 'NAME' already exists, the old value is replaced by VALUE.</dd>
</dl>
<dl> 
<dt><b>-mod_DAs</b> i0 i1 ...</dt> 
<dd>: specify the set of DataArrays to modify</dd>
<dd>e.g. <b>-mod_DAs</b> 0 4 5</dd></dl>
<dl> 
<dt>Specify the list of DataArray elements to modify.</dt> 
<dd>All the</dd> 
<dt><b>-mod_</b>* options apply to this list of DataArray indices.</dt> 
<dd>If</dd>
<dd>no <b>-mod_DAs</b> option is used, the operations apply to ALL DataArray elements.</dd> 
 
<dd>Note that the indices are zero-based, 0 .. numDA-1.</dd></dl>
<dl> 
<dt><b>-mod_gim_atr</b></dt> 
<dd>NAME VALUE : set the GIFTI NAME=VALUE attribute pair</dd>
<dd>e.g. <b>-mod_gim_atr</b> Version 3.141592</dd> 
 
<dd>Set the GIFTI element attribute corresponding to NAME to the value, VALUE.</dd> 
 
<dd>Given that numDA is computed and version will rarely change, this option will probably not feel much love.</dd></dl>
<p><b>-mod_gim_meta</b> NAME VALUE : add this pair to the GIFTI MetaData</p>
<dl> 
 
<dd>e.g. <b>-mod_gim_meta</b> date &quot;`date`&quot;</dd> 
 
<dd>Add a MetaData entry to each DataArray element for this NAME and VALUE pair. If NAME exists, VALUE will replace the old value.</dd>
</dl>
<dl> 
<dt><b>-mod_to_float</b></dt> 
<dd>: change all DataArray data to float</dd>
<dd>Convert all DataArray elements of all datasets to datatype NIFTI_TYPE_FLOAT32 (4-byte floats). If the data does not actually exist, only the attribute will be set. Otherwise all of the data will be converted. There are some types for which this operation may not be appropriate.</dd></dl>
<p><b>----------------------------------------</b></p>
<dl> 
 
<dd>creation (new dataset) options</dd>
</dl>
<dl> 
<dt><b>-new_dset</b></dt> 
<dd>: create a new GIFTI dataset</dd> 
<dt><b>-new_numDA</b></dt> 
<dd>NUMDA : new dataset will have NUMDA DataArray elements e.g. <b>-new_numDA</b> 3</dd> 
<dt><b>-new_intent</b> INTENT: DA elements will have intent INTENT</dt> 
<dd>e.g. <b>-new_intent</b> NIFTI_INTENT_FTEST</dd> 
<dt><b>-new_dtype</b></dt> 
<dd>TYPE : set datatype to TYPE e.g. <b>-new_dtype</b> NIFTI_TYPE_FLOAT32</dd>
</dl>
<p><b>-new_ndim</b> NUMDIMS : set Dimensionality to NUMDIMS (see <b>-new_dims</b>)</p>
<dl> 
<dt><b>-new_dims</b> D0...D5 : set dims[] to these 6 values</dt> 
<dd>e.g. <b>-new_ndim</b> 2 <b>-new_dims</b> 7 2 0 0 0 0</dd> 
<dt><b>-new_data</b></dt> 
<dd>: allocate space for data in created dataset</dd>
</dl>
<p><b>----------------------------------------</b></p>
<dl> 
 
<dd>comparison options</dd>
</dl>
<dl> 
<dt><b>-approx_gifti</b></dt> 
<dd>: approximate comparison of GIFTI dsets</dd>
<dd>This compares all data elements of the two GIFTI structures. The attributes, MetaData, etc. are ignored if they do not pertain directly to the data.</dd> 
 
<dd>The comparisons allow for small, fractional differences, which depend on the datatype.</dd></dl>
<dl> 
<dt><b>-compare_gifti</b></dt> 
<dd>: specifies to compare two GIFTI datasets</dd>
<dd>This compares all elements of the two GIFTI structures. The attributes, LabelTabels, MetaData are compared, and then each of the included DataArray elements. All sub-structures of the DataArrays are compared, except for the actual 'data', which requires the '-compare_data' flag.</dd> 
 
<dd>There must be exactly 2 input datasets to use this option. See example #7 for sample usage.</dd></dl>
<dl> 
<dt><b>-compare_data</b></dt> 
<dd>: flag to request comparison of the data</dd>
<dd>Data comparison is done per DataArray element.</dd> 
 
<dd>Comparing data is a separate operation from comparing GIFTI. Neither implies the other.</dd></dl>
<dl> 
<dt><b>-compare_verb</b> LEVEL</dt> 
<dd>: set the verbose level of comparisons</dd> 
<dt>Data comparison is done per DataArray element.</dt> 
<dd>Setting the</dd>
<dd>verb level will have the following effect:</dd> 
 
<dd>0 : quiet, only return whether there was a difference 1 : show whether there was a difference 2 : show whether there was a difference per DataArray 3 : show all differences</dd></dl>
<p><b>----------------------------------------</b></p>
<dl> 
 
<dd>MetaData copy options</dd>
</dl>
<dl> 
<dt><b>-copy_gifti_meta</b> MD_NAME</dt> 
<dd>: copy MetaData with name MD_NAME</dd>
<dd>e.g. <b>-copy_gifti_meta</b> AFNI_History</dd> 
 
<dd>Copy the MetaData with the given name from the first input dataset to the second (last). This applies to MetaData at the GIFTI level (not in the DataArray elements).</dd></dl>
<dl> 
<dt><b>-copy_DA_meta</b> MD_NAME</dt> 
<dd>: copy MetaData with name MD_NAME</dd>
<dd>e.g. <b>-copy_DA_meta</b> intent_p1</dd> 
 
<dd>Copy the MetaData with the given name from the first input dataset to the second (last). This applies to MetaData at DataArray level.</dd> 
 
<dd>This will apply to all DataArray elements, unless the <b>-DA_index_list</b> option is used to specify a zero-based index list.</dd> 
 
<dd>see also <b>-DA_index_list</b></dd></dl>
<p><b>------------------------------------------------------------</b> see the GIfTI community web site at:</p>
<dl> 
 
<dd>http://www.nitrc.org/projects/gifti</dd>
</dl>
<p>R Reynolds, National Institutes of Health <b>------------------------------------------------------------</b></p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gifti_tool</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gifti_tool</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gifti_tool</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
