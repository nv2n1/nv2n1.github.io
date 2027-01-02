---
title: "llapi_layout(7)"
name: "llapi_layout"
section: "7"
letter: "l"
url: "/docs/linux/man/7-llapi_layout/"
description: "llapi_layout – abstract interface to the layout of a Lustre file"
---

<p>llapi_layout – abstract interface to the layout of a Lustre file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>llapi_layout</b> family of functions provides an abstract interface to manipulating the layout information of a file in a Lustre filesystem. Layouts are represented by the opaque data type <b>struct llapi_layout</b> which is passed as a handle to the various functions.</p>
<p>A layout has a number of attributes that describe how a file's data are stored in the filesystem. These include stripe count, stripe size, RAID pattern, pool name, and the OST index associated with each stripe. In more complex layouts, a file may have multiple components that describe a different layout for separate regions of the file. Refer to the Lustre Operations Manual for detailed descriptions of these attributes. For each attribute, there exists a pair of functions with the suffixes <b>_get</b> and <b>_set</b> that are used to read and assign the attribute value in a given layout.</p>
<p>Using this interface to create a file might consist of the following steps.</p>
<dl> 
<dt>•</dt> 
<dd>Allocate <b>struct llapi_layout</b> with <b><a href="/docs/linux/man/3-llapi_layout_alloc/">llapi_layout_alloc</a></b>(3).</dd> 
<dt>•</dt> 
<dd>Assign attribute values using the <b>llapi_layout_*_set (3)</b> functions.</dd> 
<dt>•</dt> 
<dd>Create the file using <b><a href="/docs/linux/man/3-llapi_layout_file_create/">llapi_layout_file_create</a></b>(3).</dd> 
<dt>•</dt> 
<dd>Free the layout memory using <b><a href="/docs/linux/man/3-llapi_layout_free/">llapi_layout_free</a></b>(3).</dd>
</dl>
<p>Similarly, these steps might be used to read a file layout:</p>
<dl> 
<dt>•</dt> 
<dd>One can allocate and initialize a new <b>struct layout</b> from an existing file with one of the <b><a href="/docs/linux/man/3-llapi_layout_get_by_path/">llapi_layout_get_by_path</a></b>(3), <b><a href="/docs/linux/man/3-llapi_layout_get_by_fd/">llapi_layout_get_by_fd</a></b>(3), <b><a href="/docs/linux/man/3-llapi_layout_get_by_fid/">llapi_layout_get_by_fid</a></b>(3), or <b><a href="/docs/linux/man/3-llapi_layout_get_by_xattr/">llapi_layout_get_by_xattr</a></b>(3) functions.</dd> 
<dt>•</dt> 
<dd>To access attribute values from <b>struct llapi_layout</b> use the <b>llapi_layout_*_get (3)</b> functions.</dd> 
<dt>•</dt> 
<dd>To free the previously allocated layout memory use <b><a href="/docs/linux/man/3-llapi_layout_free/">llapi_layout_free</a></b>(3).</dd>
</dl>
<p>Using this interface to create a file with composite layout consists of the following steps:</p>
<dl> 
<dt>•</dt> 
<dd>Allocate first layout component with <b><a href="/docs/linux/man/3-llapi_layout_alloc/">llapi_layout_alloc</a></b>(3).</dd> 
<dt>•</dt> 
<dd>Assign attribute values using the <b>llapi_layout_*_set (3)</b> functions.</dd> 
<dt>•</dt> 
<dd>Allocate second layout component with <b><a href="/docs/linux/man/3-llapi_layout_alloc/">llapi_layout_alloc</a></b>(3).</dd> 
<dt>•</dt> 
<dd>Add the second layout into the first one using <b><a href="/docs/linux/man/3-llapi_layout_comp_add/">llapi_layout_comp_add</a></b>(3).</dd> 
<dt>•</dt> 
<dd>Assign attribute values to second layout using the <b>llapi_layout_*_set</b>(3) functions.</dd> 
<dt>•</dt> 
<dd>Repeat above two steps to add more components.</dd> 
<dt>•</dt> 
<dd>Create the file using <b><a href="/docs/linux/man/3-llapi_layout_file_create/">llapi_layout_file_create</a></b>(3).</dd> 
<dt>•</dt> 
<dd>Free the layout memory using <b><a href="/docs/linux/man/3-llapi_layout_free/">llapi_layout_free</a></b>(3).</dd>
</dl> <h2>BUGS</h2>
<p>Setting the OST index number is only supported for stripe number 0.</p>
<p>The RAID pattern may only be set to 0.</p> <h2>EXAMPLES</h2>
<p>Example 1: Create file with specified layout, then query the layout attributes.</p>

<pre>{
	/* Allocate layout */
	struct llapi_layout *layout = llapi_layout_alloc();
	/* Set attributes of layout */
	llapi_layout_stripe_count_set(layout, count);
	llapi_layout_stripe_size_set(layout, size);
	/* Create file with specified layout */
	fd = llapi_layout_file_create(path, 0, 0640, layout);
	/* Free layout */
	llapi_layout_free(layout);
	/* Retrieve layout from file */
	layout = llapi_layout_get_by_path(path, 0);
	/* Get attributes of layout */
	llapi_layout_stripe_size_get(layout, &amp;size),
	llapi_layout_stripe_count_get(layout, &amp;count);
	/* Free layout */
	llapi_layout_free(layout);
}</pre>
<p>Example 2: Create file with composite layout.</p>

<pre>{
	struct llapi_layout *head, *comp;
	/* Create first component */
	head = llapi_layout_alloc();
	llapi_layout_stripe_count_set(head, 1);
	llapi_layout_stripe_size_set(head, 1048576);
	llapi_layout_comp_extent_set(NULL, head, 0, 2097152); //[0, 2M)
	/* Create the second component */
	comp = llapi_layout_alloc();
	llapi_layout_comp_add(head, comp);
	llapi_layout_comp_extent_set(head, comp, 2097152, 67108864); //[2M, 64M)
	llapi_layout_stripe_count_set(comp, 4);
	/* Create the third component */
	comp = llapi_layout_alloc();
	llapi_layout_comp_add(head, comp);
	llapi_layout_comp_extent_set(head, comp, 67108864,
			     (uint64_t)-1); //[64M, EOF)
	llapi_layout_stripe_count_set(comp, LLAPI_LAYOUT_WIDE);
	/* Create file with specified composite layout */
	fd = llapi_layout_file_create(path, 0, 0640, head);
	/* Free layout */
	llapi_layout_free(head);
}</pre>
<p>Example 3: Traverse components of a composite layout.</p>

<pre>{
	/* Retrieve composite layout from file */
	layout = llapi_layout_get_by_path(path, 0);
	/* Move cursor to the first component */
	rc = llapi_layout_comp_use(layout, LLAPI_LAYOUT_COMP_USE_FIRST);
	/* Traverse all components */
	while (rc == 0) {
		/* Get attributes of each component */
		llapi_layout_stripe_count_get(comp, &amp;count);
		llapi_layout_stripe_size_get(comp, &amp;size);
		llapi_layout_comp_extent_get(layout, &amp;start, &amp;end);
		/* Advance cursor */
		rc = llapi_layout_comp_use(layout, LLAPI_LAYOUT_COMP_USE_NEXT);
	};
	/* Free layout */
	llapi_layout_free(layout);
}</pre> <h2>AVAILABILITY</h2>
<p><b>llapi_layout</b> is part of the <b>lustre</b>(7) user application interface library since release 2.7.0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lfs/">lfs</a></b>(1), <b><a href="/docs/linux/man/1-lfs-setstripe/">lfs-setstripe</a></b>(1), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/3-llapi_layout_alloc/">llapi_layout_alloc</a></b>(3), <b><a href="/docs/linux/man/3-llapi_layout_comp_add/">llapi_layout_comp_add</a></b>(3), <b><a href="/docs/linux/man/3-llapi_layout_comp_del/">llapi_layout_comp_del</a></b>(3), <b><a href="/docs/linux/man/3-llapi_layout_comp_extent_get/">llapi_layout_comp_extent_get</a></b>(3), <b><a href="/docs/linux/man/3-llapi_layout_comp_extent_set/">llapi_layout_comp_extent_set</a></b>(3), <b><a href="/docs/linux/man/3-llapi_layout_comp_flags_clear/">llapi_layout_comp_flags_clear</a></b>(3), <b><a href="/docs/linux/man/3-llapi_layout_comp_flags_get/">llapi_layout_comp_flags_get</a></b>(3), <b><a href="/docs/linux/man/3-llapi_layout_comp_flags_set/">llapi_layout_comp_flags_set</a></b>(3), <b><a href="/docs/linux/man/3-llapi_layout_comp_id_get/">llapi_layout_comp_id_get</a></b>(3), <b><a href="/docs/linux/man/3-llapi_layout_comp_use/">llapi_layout_comp_use</a></b>(3), <b><a href="/docs/linux/man/3-llapi_layout_comp_use_id/">llapi_layout_comp_use_id</a></b>(3), <b><a href="/docs/linux/man/3-llapi_layout_file_comp_add/">llapi_layout_file_comp_add</a></b>(3), <b><a href="/docs/linux/man/3-llapi_layout_file_comp_del/">llapi_layout_file_comp_del</a></b>(3), <b><a href="/docs/linux/man/3-llapi_layout_file_create/">llapi_layout_file_create</a></b>(3), <b><a href="/docs/linux/man/3-llapi_layout_file_open/">llapi_layout_file_open</a></b>(3), <b><a href="/docs/linux/man/3-llapi_layout_free/">llapi_layout_free</a></b>(3), <b><a href="/docs/linux/man/3-llapi_layout_get_by_fd/">llapi_layout_get_by_fd</a></b>(3), <b><a href="/docs/linux/man/3-llapi_layout_get_by_fid/">llapi_layout_get_by_fid</a></b>(3), <b><a href="/docs/linux/man/3-llapi_layout_get_by_path/">llapi_layout_get_by_path</a></b>(3), <b><a href="/docs/linux/man/3-llapi_layout_get_by_xattr/">llapi_layout_get_by_xattr</a></b>(3), <b><a href="/docs/linux/man/3-llapi_layout_ost_index_get/">llapi_layout_ost_index_get</a></b>(3), <b><a href="/docs/linux/man/3-llapi_layout_ost_index_reset/">llapi_layout_ost_index_reset</a></b>(3), <b><a href="/docs/linux/man/3-llapi_layout_ost_index_set/">llapi_layout_ost_index_set</a></b>(3), <b><a href="/docs/linux/man/3-llapi_layout_pattern_get/">llapi_layout_pattern_get</a></b>(3), <b><a href="/docs/linux/man/3-llapi_layout_pattern_set/">llapi_layout_pattern_set</a></b>(3), <b><a href="/docs/linux/man/3-llapi_layout_pool_name_get/">llapi_layout_pool_name_get</a></b>(3), <b><a href="/docs/linux/man/3-llapi_layout_pool_name_set/">llapi_layout_pool_name_set</a></b>(3), <b><a href="/docs/linux/man/3-llapi_layout_stripe_count_get/">llapi_layout_stripe_count_get</a></b>(3), <b><a href="/docs/linux/man/3-llapi_layout_stripe_count_set/">llapi_layout_stripe_count_set</a></b>(3), <b><a href="/docs/linux/man/3-llapi_layout_stripe_size_get/">llapi_layout_stripe_size_get</a></b>(3), <b><a href="/docs/linux/man/3-llapi_layout_stripe_size_set/">llapi_layout_stripe_size_set</a></b>(3), <b>lustre</b>(7), <b>lustreapi</b>(7)</p>
