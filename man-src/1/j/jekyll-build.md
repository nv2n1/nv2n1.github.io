---
title: "jekyll-build(1)"
name: "jekyll-build"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jekyll-build/"
description: "jekyll_build – build a website from its sources"
---

<p>jekyll_build – build a website from its sources</p>
 <h2>USAGE</h2>
<p><b>jekyll build [</b><i>options...</i><b>]</b></p>
 <h2>OPTIONS</h2>
<p>The following options control the <b>build</b> command.</p>
<dl> 
<dt><b>--config </b><i>CONFIG_FILE</i><b>[,</b><i>CONFIG_FILE2</i><b>,...]</b></dt> 
<dd>Use one or more (custom) configuration files instead of or together with <i>_config.yml</i>. Settings specified in later files override earlier definitions.</dd> 
<dt><b>-b, --baseurl </b><i>URL</i></dt> 
<dd>Serve the website from the given base <i>URL</i>.</dd> 
<dt><b>-I, --incremental</b></dt> 
<dd>Enable incremental rebuilds. Only generate documents and pages that were updated since the previous build. The file <i>.jekyll-metadata</i> keeps track of both file modification times and inter-document dependencies.</dd> 
<dt><b>-w, --[no-]watch</b></dt> 
<dd>Watch for changes and rebuild the changed sites from source. This</dd> 
<dt><b>--limit_posts </b><i>MAX_POSTS</i></dt> 
<dd>Limit the number of posts to parse and publish.</dd> 
<dt><b>--future</b></dt> 
<dd>Publish posts or collection documents with a future date.</dd> 
<dt><b>-D, --drafts</b></dt> 
<dd>Process and render posts in the _drafts folder (defaults to <i>no</i>).</dd> 
<dt><b>--unpublished</b></dt> 
<dd>Render posts that are marked as unpublished (defaults to <i>no</i>).</dd> 
<dt><b>--force_polling</b></dt> 
<dd>Force watch to use polling.</dd> 
<dt><b>--lsi</b></dt> 
<dd>Use a Latent Semantic Indexer (LSI) like <i>classifier-reborn</i> for an improved related posts feature.</dd> 
<dt><b>--strict_front_matter</b></dt> 
<dd>Fail the build if errors are present in the front matter.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Silence output.</dd> 
<dt><b>-V, --verbose</b></dt> 
<dd>Print verbose output.</dd>
</dl>
<p>For a list of general options please read the <b>jekyll</b>(1) manual page.</p>
 <h2>SEE ALSO</h2>
<p><b>jekyll-serve</b>(1)<b>,</b> <b>jekyll</b>(1)</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by <b>Daniel Leidert</b> &lt;dleidert@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
