---
title: "gguf-new-metadata(1)"
name: "gguf-new-metadata"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gguf-new-metadata/"
description: "gguf-new-metadata – gguf-new-metadata"
---

<p>gguf-new-metadata – gguf-new-metadata</p> <h2>DESCRIPTION</h2>
<p>usage: gguf-new-metadata [-h] [--general-name &quot;name&quot;]</p>
<dl> 
<dt>[--general-description &quot;Description ...&quot;]</dt> 
<dd>[--chat-template &quot;{% ... %} ...&quot;] [--chat-template-config tokenizer_config.json] [--chat-template-file chat_template.jinja] [--pre-tokenizer &quot;pre tokenizer&quot;] [--remove-metadata general.url] [--special-token bos | eos | eot | eom | unknown | seperator | padding | mask | fim_pre | fim_suf | fim_mid | fim_pad | fim_rep | fim_sep | prefix | suffix | middle &quot;&lt;token&gt;&quot;] [--special-token-by-id bos | eos | eot | eom | unknown | seperator | padding | mask | fim_pre | fim_suf | fim_mid | fim_pad | fim_rep | fim_sep | prefix | suffix | middle 0] [--force] [--verbose] input output</dd>
</dl>
<p>Make a copy of a GGUF file with new metadata</p> <h3>positional arguments:</h3>
<dl> 
<dt>input</dt> 
<dd>GGUF format model input filename</dd> 
<dt>output</dt> 
<dd>GGUF format model output filename</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--general-name</b> &quot;name&quot;</dt> 
<dd>The models general.name</dd> 
<dt><b>--general-description</b> &quot;Description ...&quot;</dt> 
<dd>The models general.description</dd> 
<dt><b>--chat-template</b> &quot;{% ... %} ...&quot;</dt> 
<dd>Chat template string (or JSON string containing templates)</dd> 
<dt><b>--chat-template-config</b> tokenizer_config.json</dt> 
<dd>Config file containing chat template(s)</dd> 
<dt><b>--chat-template-file</b> chat_template.jinja</dt> 
<dd>Jinja file containing chat template</dd> 
<dt><b>--pre-tokenizer</b> &quot;pre tokenizer&quot;</dt> 
<dd>The models tokenizer.ggml.pre</dd> 
<dt><b>--remove-metadata</b> general.url</dt> 
<dd>Remove metadata (by key name) from output model</dd> 
<dt><b>--special-token</b> bos | eos | eot | eom | unknown | seperator | padding | mask | fim_pre | fim_suf | fim_mid | fim_pad | fim_rep | fim_sep | prefix | suffix | middle &quot;&lt;token&gt;&quot;</dt> 
<dd>Special token by value</dd> 
<dt><b>--special-token-by-id</b> bos | eos | eot | eom | unknown | seperator | padding | mask | fim_pre | fim_suf | fim_mid | fim_pad | fim_rep | fim_sep | prefix | suffix | middle 0</dt> 
<dd>Special token by id</dd> 
<dt><b>--force</b></dt> 
<dd>Bypass warnings without confirmation</dd> 
<dt><b>--verbose</b></dt> 
<dd>Increase output verbosity</dd>
</dl>
