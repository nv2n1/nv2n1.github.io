---
title: "rt-assets-import-csv-5(1)"
name: "rt-assets-import-csv-5"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rt-assets-import-csv-5/"
description: "rt-assets-import – import assets to rt"
---

<p>rt-assets-import – import assets to rt</p> <h2>SYNOPSIS</h2>
<pre><code>    rt-assets-import /path/to/assets.csv
    rt-assets-import --update /path/to/assets.csv</code></pre><h2>DESCRIPTION</h2>
<p>This script will import/update assets from a CSV into rt. See RT::Extension::Assets::Import::CSV for configuration.</p> <h2>OPTIONS</h2>
<dl> 
<dt>&quot;--config&quot; <i>file</i> or &quot;-c&quot; <i>file</i></dt> 
<dd>Provides an explicit extra configuration file which is loaded before any other configuration files. This is useful to provide per-import &quot;AssetsImportUniqueCF&quot; and &quot;AssetsImportFieldMapping&quot; settings if you are importing from multiple sources with differing columns. If this option is used, <i>RT_SiteConfig.pm</i> should <b>not</b> contain a setting for &quot;AssetsImportFieldMapping&quot; -- otherwise the two hashes will be merged, which will produce unexpected behavior.</dd> 
<dt>&quot;--update&quot;</dt> 
<dd>Without this option, existing assets (as determined by matching &quot;AssetsImportUniqueCF&quot; values) are left untouched. With this option provided, records will be updated based on their values in the CSV.</dd> 
<dt>&quot;--insert&quot;</dt> 
<dd>By default, assets without a &quot;AssetsImportUniqueCF&quot; values will produce a warning; with this flag, they will be inserted (generating their own id as needed) after all other operations.</dd> 
<dt>&quot;--mdy&quot;, &quot;--dmy&quot;</dt> 
<dd>Force RT to parse dates as &quot;mm/dd/yy&quot; or &quot;dd/mm/yy&quot;, respectively. In the absence of this option, RT will default to the &quot;DateDayBeforeMonth&quot; setting, which defaults to &quot;dd/mm/yy&quot;.</dd> 
<dt>dry-run</dt> 
<dd>If this option is provided, the script will only read the CSV and perform sanity checks, but will not import or update any assets.</dd> 
<dt>&quot;--debug&quot;</dt> 
<dd>Provide verbose output to STDERR during the import.</dd>
</dl>
