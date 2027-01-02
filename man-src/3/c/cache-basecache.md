---
title: "Cache::BaseCache(3)"
name: "cache-basecache"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-basecache/"
description: "Cache::BaseCache – abstract cache base class"
---

<p>Cache::BaseCache -- abstract cache base class</p> <h2>DESCRIPTION</h2>
<p>BaseCache provides functionality common to all instances of a cache. It differs from the CacheUtils package insofar as it is designed to be used as superclass for cache implementations.</p> <h2>SYNOPSIS</h2>
<p>Cache::BaseCache is to be used as a superclass for cache implementations. The most effective way to use BaseCache is to use the protected _set_backend method, which will be used to retrieve the persistence mechanism. The subclass can then inherit the BaseCache's implementation of get, set, etc. However, due to the difficulty inheriting static methods in Perl, the subclass will likely need to explicitly implement Clear, Purge, and Size. Also, a factory pattern should be used to invoke the _complete_initialization routine after the object is constructed.</p><pre><code>  package Cache::MyCache;
  use vars qw( @ISA );
  use Cache::BaseCache;
  use Cache::MyBackend;
  @ISA = qw( Cache::BaseCache );
  sub new
  {
    my ( $self ) = _new( @_ );
    $self-&gt;_complete_initialization( );
    return $self;
  }
  sub _new
  {
    my ( $proto, $p_options_hash_ref ) = @_;
    my $class = ref( $proto ) || $proto;
    my $self = $class-&gt;SUPER::_new( $p_options_hash_ref );
    $self-&gt;_set_backend( new Cache::MyBackend( ) );
    return $self;
  }
  sub Clear
  {
    foreach my $namespace ( _Namespaces( ) )
    {
      _Get_Backend( )-&gt;delete_namespace( $namespace );
    }
  }
  sub Purge
  {
    foreach my $namespace ( _Namespaces( ) )
    {
      _Get_Cache( $namespace )-&gt;purge( );
    }
  }
  sub Size
  {
    my $size = 0;
    foreach my $namespace ( _Namespaces( ) )
    {
      $size += _Get_Cache( $namespace )-&gt;size( );
    }
    return $size;
  }</code></pre><h2>SEE ALSO</h2>
<p>Cache::Cache, Cache::FileCache, Cache::MemoryCache</p> <h2>AUTHOR</h2>
<p>Original author: DeWitt Clinton &lt;dewitt@unto.net&gt;</p>
<p>Last author: $Author: dclinton $</p>
<p>Copyright (C) 2001-2003 DeWitt Clinton</p>
