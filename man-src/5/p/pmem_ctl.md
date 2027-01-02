---
title: "pmem_ctl(5)"
name: "pmem_ctl"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pmem_ctl/"
description: "ctl – interface for examination and modification of the library’s internal state."
---

<p>ctl – interface for examination and modification of the library’s internal state.</p> <h2>DESCRIPTION</h2>
<p>The CTL namespace is organized in a tree structure. Starting from the root, each node can be either internal, containing other elements, or a leaf. Internal nodes themselves can only contain other nodes and cannot be entry points. There are two types of those nodes: <i>named</i> and <i>indexed</i>. Named nodes have string identifiers. Indexed nodes represent an abstract array index and have an associated string identifier. The index itself is provided by the user. A collection of indexes present on the path of an entry point is provided to the handler functions as name and index pairs.</p>
<p>Entry points are the leaves of the CTL namespace structure. Each entry point can read from the internal state, write to the internal state, exec a function or a combination of these operations.</p>
<p>The entry points are listed in the following format:</p>
<p>name | r(ead)w(rite)x(ecute) | global/- | read argument type | write argument type | exec argument type | config argument type</p>
<p>A description of <b>pmem_ctl</b> functions can be found on the following manual pages: <b>libpmemblk_ctl_get</b>(3), <b>libpmemlog_ctl_get</b>(3), <b>libpmemobj_ctl_get</b>(3)</p> <h2>CTL EXTERNAL CONFIGURATION</h2>
<p>In addition to direct function call, each write entry point can also be set using two alternative methods.</p>
<p>The first method is to load a configuration directly from the <b>PMEMBLK_CONF</b>/ <b>PMEMLOG_CONF</b>/ <b>PMEMOBJ_CONF</b> environment variable. A properly formatted ctl config string is a single-line sequence of queries separated by `;':</p>
<dl> 
 
<dd> <pre>query0;query1;...;queryN
    </pre> </dd>
</dl>
<p>A single query is constructed from the name of the ctl write entry point and the argument, separated by `=':</p>
<dl> 
 
<dd> <pre>entry_point=entry_point_argument
    </pre> </dd>
</dl>
<p>The entry point argument type is defined by the entry point itself, but there are three predefined primitives:</p>
<dl> 
 
<dd> <pre>*) integer: represented by a sequence of [0-9] characters that form
    a single number.
*) boolean: represented by a single character: y/n/Y/N/0/1, each
    corresponds to true or false. If the argument contains any
    trailing characters, they are ignored.
*) string: a simple sequence of characters.
    </pre> </dd>
</dl>
<p>There are also complex argument types that are formed from the primitives separated by a `,':</p>
<dl> 
 
<dd> <pre>first_arg,second_arg
    </pre> </dd>
</dl>
<p>In summary, a full configuration sequence looks like this:</p>
<dl> 
 
<dd> <pre>(first_entry_point)=(arguments, ...);...;(last_entry_point)=(arguments, ...);
    </pre> </dd>
</dl>
<p>As an example, to set both prefault at_open and at_create variables:</p>
<dl> 
 
<dd> <pre>PMEMBLK_CONF=&quot;prefault.at_open=1;prefault.at_create=1&quot;
    </pre> </dd>
</dl>
<p>The second method of loading an external configuration is to set the <b>PMEMBLK_CONF_FILE</b>/ <b>PMEMLOG_CONF_FILE</b>/ <b>PMEMOBJ_CONF_FILE</b> environment variable to point to a file that contains a sequence of ctl queries. The parsing rules are all the same, but the file can also contain white-spaces and comments.</p>
<p>To create a comment, simply use `#' anywhere in a line and everything afterwards, until a new line, will be ignored.</p>
<p>An example configuration file:</p>
<dl> 
 
<dd> <pre>#########################
# My pmemblk configuration
#########################
#
# Global settings:
prefault. # modify the behavior of pre-faulting
    at_open = 1; # prefault when the pool is opened
prefault.
    at_create = 0; # but don't prefault when it's created
# Per-pool settings:
# ...
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>libpmemblk_ctl_get</b>(3), <b>libpmemlog_ctl_get</b>(3), <b>libpmemobj_ctl_get</b>(3) and <b>&lt;https://pmem.io&gt;</b></p>
