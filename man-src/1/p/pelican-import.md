---
title: "pelican-import(1)"
name: "pelican-import"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pelican-import/"
description: "usage: – import from a feed, Wordpress, or Dotclear files"
---

<p>usage: – import from a feed, Wordpress, or Dotclear files</p> <h2>DESCRIPTION</h2>
<p>usage: pelican-import [-h] [--blogger] [--dotclear] [--medium] [--tumblr]</p>
<dl> 
<dt>[--wpfile] [--feed] [-o OUTPUT] [-m MARKUP] [--dir-cat]</dt> 
<dd>[--dir-page] [--filter-author AUTHOR] [--strip-raw] [--wp-custpost] [--wp-attach] [--disable-slugs] [-b BLOGNAME] input</dd>
</dl>
<p>Transform feed, Blogger, Dotclear, Tumblr, or WordPress files into reST (rst) or Markdown (md) files. Be sure to have pandoc installed.</p> <h3>positional arguments:</h3>
<dl> 
<dt>input</dt> 
<dd>The input file to read</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--blogger</b></dt> 
<dd>Blogger XML export (default: False)</dd> 
<dt><b>--dotclear</b></dt> 
<dd>Dotclear export (default: False)</dd> 
<dt><b>--medium</b></dt> 
<dd>Medium export (default: False)</dd> 
<dt><b>--tumblr</b></dt> 
<dd>Tumblr export (default: False)</dd> 
<dt><b>--wpfile</b></dt> 
<dd>Wordpress XML export (default: False)</dd> 
<dt><b>--feed</b></dt> 
<dd>Feed to parse (default: False)</dd> 
<dt><b>-o</b> OUTPUT, <b>--output</b> OUTPUT</dt> 
<dd>Output path (default: content)</dd> 
<dt><b>-m</b> MARKUP, <b>--markup</b> MARKUP</dt> 
<dd>Output markup format (supports rst &amp; markdown) (default: rst)</dd> 
<dt><b>--dir-cat</b></dt> 
<dd>Put files in directories with categories name (default: False)</dd> 
<dt><b>--dir-page</b></dt> 
<dd>Put files recognised as pages in &quot;pages/&quot; subdirectory (blogger and wordpress import only) (default: False)</dd> 
<dt><b>--filter-author</b> AUTHOR</dt> 
<dd>Import only post from the specified author (default: None)</dd> 
<dt><b>--strip-raw</b></dt> 
<dd>Strip raw HTML code that can't be converted to markup such as flash embeds or iframes (wordpress import only) (default: False)</dd> 
<dt><b>--wp-custpost</b></dt> 
<dd>Put wordpress custom post types in directories. If used with <b>--dir-cat</b> option directories will be created as /post_type/category/ (wordpress import only) (default: False)</dd> 
<dt><b>--wp-attach</b></dt> 
<dd>(wordpress import only) Download files uploaded to wordpress as attachments. Files will be added to posts as a list in the post header. All files will be downloaded, even if they aren't associated with a post. Files will be downloaded with their original path inside the output directory. e.g. output/wpuploads/date/postname/file.jpg <b>--</b> Requires an internet connection <b>--</b> (default: False)</dd> 
<dt><b>--disable-slugs</b></dt> 
<dd>Disable storing slugs from imported posts within output. With this disabled, your Pelican URLs may not be consistent with your original posts. (default: False)</dd> 
<dt><b>-b</b> BLOGNAME, <b>--blogname</b> BLOGNAME</dt> 
<dd>Blog name (Tumblr import only) (default: None)</dd> 
<dt>[--wpfile] [--feed] [-o OUTPUT] [-m MARKUP] [--dir-cat]</dt> 
<dd>[--dir-page] [--filter-author AUTHOR] [--strip-raw] [--wp-custpost] [--wp-attach] [--disable-slugs] [-b BLOGNAME] input</dd>
</dl>
<p>pelican-import: error: the following arguments are required: input</p>
