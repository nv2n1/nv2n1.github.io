---
title: "Text::MeCab::Dict(3)"
name: "text-mecab-dict"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-mecab-dict/"
description: "Text::MeCab::Dict – Utility To Work With MeCab Dictionary"
---

<p>Text::MeCab::Dict – Utility To Work With MeCab Dictionary</p> <h2>SYNOPSIS</h2>
<pre><code>  use Text::MeCab::Dict;
  my $dict = Text::MeCab::Dict-&gt;new(
    dict_source =&gt; "/path/to/mecab-ipadic-source"
  );
  $dict-&gt;add(
    surface      =&gt; $surface,        # 表層形
    left_id      =&gt; $left_id,        # 左文脈ID
    right_id     =&gt; $right_id,       # 右文脈ID
    cost         =&gt; $cost,           # コスト
    pos          =&gt; $part_of_speech, # 品詞
    category1    =&gt; $category1,      # 品詞細分類1
    category2    =&gt; $category2,      # 品詞細分類2
    category3    =&gt; $category3,      # 品詞細分類3
    # XXX this below two parameter names need blessing from a knowing
    # expert, and is subject to change
    inflect      =&gt; $inflect,        # 活用形
    inflect_type =&gt; $inflect_type,   # 活用型
    original     =&gt; $original,       # 原形
    yomi         =&gt; $yomi,           # 読み
    pronounce    =&gt; $pronounce,      # 発音
    extra        =&gt; \@extras,        # ユーザー設定
  );
  $dict-&gt;write('foo.csv');
  $dict-&gt;rebuild();</code></pre><h2>METHODS</h2> <h3>new</h3>
<p>Creates a new instance of Text::MeCab::Dict.</p>
<p>The path to the source of mecab-ipadic is required:</p>

<pre>  my $dict = Text::MeCab::Dict-&gt;new(
    dict_source =&gt; &quot;/path/to/mecab-ipadic-source&quot;
  );
</pre>
<p>If you are in an environment where mecab-config is NOT available, you must also specify libexecdir, which is where mecab-dict-index is installed:</p>

<pre>  my $dict = Text::MeCab::Dict-&gt;new(
    dict_source =&gt; &quot;/path/to/mecab-ipadic-source&quot;,
    libexecdir  =&gt; &quot;/path/to/mecab/libexec/&quot;,
  );
</pre> <h3>add</h3>
<p>Adds a new entry to be appended to the dictionary. Please see SYNOPSIS for arguments.</p> <h3>write</h3>
<p>Writes out the entries that were added via <b>add()</b> to the specified file location. If the file name does not look like an absolute path, the name will be treated relatively from dict_source</p> <h3>rebuild</h3>
<p>Rebuilds the index. This usually requires that you are have root privileges</p> <h2>SEE ALSO</h2>
<p>http://mecab.sourceforge.net/dic.html</p>
