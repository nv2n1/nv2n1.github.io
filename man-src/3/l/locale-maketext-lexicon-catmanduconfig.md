---
title: "Locale::Maketext::Lexicon::CatmanduConfig(3)"
name: "locale-maketext-lexicon-catmanduconfig"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-maketext-lexicon-catmanduconfig/"
description: "Locale::Maketext::Lexicon::CatmanduConfig – Use Catmandu config files as a Maketext lexicon"
---

<p>Locale::Maketext::Lexicon::CatmanduConfig – Use Catmandu config files as a Maketext lexicon</p> <h2>SYNOPSIS</h2>
<pre><code>    Catmandu-&gt;{config}-&gt;{locale} = {
        en =&gt; {
            hello =&gt; "Hello"
        },
        _style =&gt; "gettext"
    };
    package MyI18N;
    use parent 'Locale::Maketext';
    use Locale::Maketext::Lexicon {
        en =&gt; [ CatmanduConfig =&gt; ["locale.en"] ],
        _style =&gt; "gettext"
    };</code></pre><h2>NOTES</h2>
<p>* the value for CatmanduConfig is an array because Locale::Maketext::Lexicon interprets regular strings as files (to be ignored)</p>
<p>* config parameter &quot;_style&quot; can be set to &quot;gettext&quot; to make use of placeholders like in Locale::Maketext::Lexicon::Gettext</p>
