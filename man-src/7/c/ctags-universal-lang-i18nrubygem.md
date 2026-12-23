---
title: "ctags-universal-lang-i18nrubygem(7)"
name: "ctags-universal-lang-i18nrubygem"
section: "7"
letter: "c"
url: "/docs/linux/man/7-ctags-universal-lang-i18nrubygem/"
description: "ctags-lang-i18nrubgem – Random notes about tagging input for I18n Ruby Gem with Universal Ctags"
---

<p>ctags-lang-i18nrubgem - Random notes about tagging input for I18n Ruby Gem with Universal Ctags</p> <h2>SYNOPSIS</h2>
<pre><code>ctags ... --extras=+s --languages=+I18nRubyGem ...
ctags ... --extras=+s --language-force=I18nRubyGem ...
ctags ... --extras=+s --map-I18nRubyGem=+.yaml ...
ctags ... --extras=+s --map-I18nRubyGem=+.yml ...</code></pre><h2>DESCRIPTION</h2>
<p>This man page gathers random notes about tagging input for I18n Ruby Gem [RUBYI18N]. I18nRubyGem is a subparser running on Yaml parser. If a top-level scalar token of a given Yaml source input is a local name [ISOCODES], I18nRubyGem activates itself. If not, I18nRubyGem does nothing.</p>
<p>&quot;input.yaml&quot;</p> 
<pre>---
ja:
  msg:
    error: エラー
    function: 関数
</pre>
<p>&quot;output.tags&quot; with &quot;--options=NONE -o - --fields=+E input.yaml&quot;</p> 
<pre>error   input.yaml      /^    error: エラー$/;&quot;    k       keyInMiddle:ja.msg      extras:subparser
function        input.yaml      /^    function: 関数$/;&quot;  k       keyInMiddle:ja.msg      extras:subparser
ja.msg.error    input.yaml      /^    error: エラー$/;&quot;    k       keyInMiddle:ja.msg      extras:subparser,localeful
ja.msg.function input.yaml      /^    function: 関数$/;&quot;  k       keyInMiddle:ja.msg      extras:subparser,localeful
msg.error       input.yaml      /^    error: エラー$/;&quot;    k       locale:ja       extras:subparser,localeless
msg.function    input.yaml      /^    function: 関数$/;&quot;  k       locale:ja       extras:subparser,localeless
</pre>
<p>With the options, the parser emits three tag entries for a key: &quot;error&quot;, &quot;js.msg.error&quot;, and &quot;msg.error&quot; for the key &quot;error&quot;, The parser emits &quot;error&quot; at the first line always.</p>
<p>To emit &quot;ja.msg.error&quot;, a <b>localeful</b> extra tag, at the fifth line always. If you specify <b>--extra=+q</b> or <b>--extra=+{qualified}</b>, ctags emits the same tag twice: a <b>localeful</b> tag, and a <b>qualified</b> tag. You can suppress the <b>localeful</b> extra tags., specify <b>--extras-I18nRubyGem=-{localeful}</b>.</p>
<p>To emit &quot;msg.error&quot;, a <b>localeless</b> extra tag, at the fifth line always. The parser creates a <b>localeless</b> extra tag by truncating the first component (e.g. &quot;ja.&quot;) from the associated full qualified extra tag (e.g. &quot;ja.msg.error&quot;). <b>localeless</b> extra is enabled by default. If you don't need <b>localeless</b> extra tags, specify <b>--extras-I18nRubyGem=-{localeless}</b>.</p>
<p>The parser doesn't make tag entries for top-level and mid-level components like <b>ja</b> and <b>msg</b> by default. If you need them, specify <b>--kinds-I18nRubyGem=+{locale}</b> and/or <b>--kinds-I18nRubyGem=+{keyInMiddle}</b>.</p> <h2>KNOWN BUGS</h2>
<p>The mechanism activating I18nRubyGem subparser doesn't work well for YAML source input containing multiple documents.</p> <h2>SEE ALSO</h2>
<p>ctags(1)</p> <h2>REFERENCES</h2>
<dl> 
<dt>[RUBYI18N]</dt> 
<dd>Ruby I18n, &lt;https://github.com/ruby-i18n/i18n&gt;</dd> 
<dt>[ISOCODES]</dt> 
<dd>iso-codes, &lt;https://salsa.debian.org/iso-codes-team/iso-codes&gt; <p>Expected feature: yaml</p> </dd>
</dl>
