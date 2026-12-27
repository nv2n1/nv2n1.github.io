---
title: "rlm_sqlippool_tool(8)"
name: "rlm_sqlippool_tool"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rlm_sqlippool_tool/"
description: "rlm_sqlippool_tool – manage SQL IP pools"
---

<p>rlm_sqlippool_tool – manage SQL IP pools</p> <h2>SYNOPSIS</h2>
<p>rlm_sqlippool_tool -p pool_name -s range_start -e range_end -t table_name -d -f raddb_dir -i instance [-c capacity] [-x existing_ips_file]</p><p>rlm_sqlippool_tool -y pool_defs_yaml_file -t table_name -d -f raddb_dir -i instance [-x existing_ips_file]</p><h2>DESCRIPTION</h2>
<p><b>rlm_sqlippool_tool</b> is a tool to manage IP address in SQL IP pools as used by FreeRADIUS. It will either output SQL that can be used to manipulate the database or will interact directly with a database to populate an IP pool table.</p>
<p>The format of the SQL output or the commands operated on the database are based on the default FreeRADIUS ippool schemas. The fields populated are <i>pool_name</i> and <i>framedipaddress</i>. All other fields are left to be populated with their database defaults.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-c <i>capacity</i></dt> 
<dd>Number of IP addreses to populate the pool with. Defaults to 65536, or the maximum number that can be provisioned between the start and end of the range.</dd> 
<dt>-d <i>dialect</i></dt> 
<dd>SQL dialect to use in producing the output.</dd> 
<dt>-e <i>range_end</i></dt> 
<dd>End IP address in the pool range. Either IPv4 or IPv6 addresses are allowed.</dd> 
<dt>-f <i>raddb_dir</i></dt> 
<dd>Directory containing the FreeRADIUS configuration. If this option is specified, then <b>rlm_sqlippool_tool</b> will parse the configuration and attempt to talk directly to the database server specified in the FreeRADIUS configuration.</dd> 
<dt>-i <i>instance</i></dt> 
<dd>Used in conjuction with -f. Specifies the name of the sql module instance to parse in the FreeRADIUS configuration. Defaults to <i>sql</i>.</dd> 
<dt>-p <i>pool_name</i></dt> 
<dd>The pool name to populate.</dd> 
<dt>-s <i>range_start</i></dt> 
<dd>Start IP address in the pool range. Either IPv4 or IPv6 addresses are allowed.</dd> 
<dt>-t <i>table_name</i></dt> 
<dd>Name of the table in the database to populate.</dd> 
<dt>-x <i>existing_ips_file</i></dt> 
<dd>A file containing exsiting IP addresses in the pool. Use of this allows for more controlled growth of a sparesly populated pool.</dd> 
<dt>-y <i>pool_defs_yaml_file</i></dt> 
<dd>A YAML formatted file containing specifications for a number of pools.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To produce MySQL formatted SQL for a pool named <i>local</i> populated with addresses from 10.0.0.1 to 10.0.0.199:</p>
 <pre>$ rlm_sqlippool_tool -p local -s 10.0.0.1 -e 10.0.0.199 \
    -t dhcpippool -d mysql</pre> 
<p>To do the same but directly interacting with the SQL module configured in the FreeRADIUS configuration under <i>/etc/freeradius/3.0</i>:</p>
 <pre>$ rlm_sqlippool_tool -p local -s 10.0.0.1 -e 10.0.0.199 \
    -t dhcpippool -f /etc/freeradius/3.0</pre> 
<p>To use a YAML file to specify the pool ranges to be populated, outputting PostgreSQL formatted SQL:</p>
 <pre>$ rlm_sqlippool_tool -y pools.yaml -t dhcpippool -d postgresql</pre>  <h2>YAML FORMAT</h2>
<p>A YAML file to populate multiple pools should be formatted like this:</p>
 <pre>pool_with_a_single_contiguous_range:
  - start:    192.0.2.3
    end:      192.0.2.250
pool_with_a_single_sparse_range:
  - start:    10.10.10.0
    end:      10.10.20.255
    capacity: 200
pool_with_multiple_ranges:
  - start:    10.10.10.1
    end:      10.10.10.253
  - start:    10.10.100.0
    end:      10.10.199.255
    capacity: 1000
v6_pool_with_contiguous_range:
  - start:    '2001:db8:1:2:3:4:5:10'
    end:      '2001:db8:1:2:3:4:5:7f'
v6_pool_with_sparse_range:
  - start:    '2001:db8:1:2::'
    end:      '2001:db8:1:2:ffff:ffff:ffff:ffff'
    capacity: 200</pre>  <h2>PREREQUISITES</h2>
<p>To output formatted SQL, the Perl Template::Toolkit module is required.</p>
<p>Direct connection to databases is done using Perl DBI. The appropriate Perl DBD driver needs to be installed to enable this functionality.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-radiusd-conf/">radiusd.conf</a>(5), raddb/mods-available/sql</p> <h2>AUTHORS</h2>
<p>Nick Porter &lt;nick@portercomputing.co.uk&gt;</p>
