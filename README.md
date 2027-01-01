# Awesome Blood

![Awesome Blood logo and banner](assets/banner.svg)

[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)

Find libraries for [Blood](https://blood-lang.org/) and see what people are building with it. Each listing links to the project and describes what you can use it for.

[Web & APIs](#web-and-apis) · [MCP](#model-context-protocol-mcp) · [Data & storage](#data-and-storage) · [UI & developer tools](#ui-and-developer-tools) · [Apps](#apps-built-with-blood) · [Submit a project](#contribute)

Blood is [pre-alpha](https://github.com/anomalyco/blood). Check a project's compiler version before adopting it. Entries labeled **official** are maintained in the Blood repository.

## Packages

### Web and APIs

- [artery](https://github.com/DavideCarvalho/artery): Build web apps and APIs with controllers, an ORM, background jobs, and real-time features.
- [blood-net](https://github.com/monikalnbo/blood-net): Use standalone modules for HTTP messages, MCP, and OpenAI-compatible protocols.
- [Bloodline](https://github.com/anything-that-has-blood/bloodline): Build web apps and typed JSON APIs with composable handlers and sessions.
- [Bloody](https://github.com/onurceri/bloodyapi): Turn typed Blood functions into HTTP endpoints with OpenAPI docs and in-memory tests.
- [grpc](https://github.com/anomalyco/blood/tree/dev/pkg/grpc) (official): Build gRPC clients and servers.
- [http](https://github.com/anomalyco/blood/tree/dev/pkg/http) (official): Build HTTP/1.1 and HTTP/2 clients and servers with routing, OpenAPI, SSE, and WebSockets.
- [hyper-blood](https://github.com/tunnckoCoreHQ/hyper-blood): Define an API once and generate an HTTP server, OpenAPI docs, an MCP interface, and typed clients.
- [jsonrpc](https://github.com/anomalyco/blood/tree/dev/pkg/jsonrpc) (official): Encode JSON-RPC 2.0 messages and build clients or servers.
- [openai-blood](https://github.com/Varethic/openai-blood): Call OpenAI-compatible APIs with typed operations and streaming responses.
- [Tokiobleeds](https://github.com/yuriharrison/Tokiobleeds): Handle multiple TCP connections in one event loop and set a deadline for each connection.

### Model Context Protocol (MCP)

- [blood-mcp by msalexms](https://github.com/msalexms/blood-mcp): Add an MCP server over stdio or Streamable HTTP with tools, resources, and prompts.
- [mcp](https://github.com/anomalyco/blood/tree/dev/pkg/mcp) (official): Implement a Blood MCP server and connect it over stdio.
- [mcp-blood by phil65](https://github.com/phil65/mcp-blood): Build MCP clients and servers over stdio or HTTP with typed tools.
- [mcp_http](https://github.com/pjtf93/blood-mcp-http): Add Streamable HTTP transport to Blood's `mcp` package and route requests through `http.App`.

### Data and storage

- [arrow](https://github.com/anomalyco/blood/tree/dev/pkg/arrow) (official): Work with Apache Arrow arrays, record batches, and IPC files.
- [bsqlite](https://github.com/anomalyco/blood/tree/dev/pkg/bsqlite) (official): Read and write SQLite 3 database files using a Blood implementation.
- [csv](https://github.com/anomalyco/blood/tree/dev/pkg/csv) (official): Read and write CSV and TSV files.
- [kv](https://github.com/anomalyco/blood/tree/dev/pkg/kv) (official): Store key-value data in an embedded database.
- [parquet](https://github.com/anomalyco/blood/tree/dev/pkg/parquet) (official): Read Apache Parquet files.
- [pdf](https://github.com/anomalyco/blood/tree/dev/pkg/pdf) (official): Read, split, and merge PDFs or extract their raw text.
- [pg](https://github.com/anomalyco/blood/tree/dev/pkg/pg) (official): Connect to PostgreSQL.
- [proto](https://github.com/anomalyco/blood/tree/dev/pkg/proto) (official): Encode and decode Protobuf messages or generate schema bindings.
- [redis](https://github.com/anomalyco/blood/tree/dev/pkg/redis) (official): Connect to Redis.
- [sql](https://github.com/anomalyco/blood/tree/dev/pkg/sql) (official): Query SQLite and PostgreSQL through a shared SQL interface.
- [toml](https://github.com/anomalyco/blood/tree/dev/pkg/toml) (official): Parse, edit, and format TOML while preserving comments.
- [yaml](https://github.com/anomalyco/blood/tree/dev/pkg/yaml) (official): Read and write YAML 1.2.2 documents.

### UI and developer tools

- [image](https://github.com/anomalyco/blood/tree/dev/pkg/image) (official): Decode, resize, and encode images.
- [md](https://github.com/anomalyco/blood/tree/dev/pkg/md) (official): Render Markdown and GitHub Flavored Markdown to HTML or terminal text.
- [mermaid](https://github.com/anomalyco/blood/tree/dev/pkg/mermaid) (official): Lay out Mermaid diagrams and export them as SVG.
- [regex](https://github.com/anomalyco/blood/tree/dev/pkg/regex) (official): Match text with regular expressions.
- [tree_sitter](https://github.com/anomalyco/blood/tree/dev/pkg/tree_sitter) (official): Parse source using Tree-sitter grammars and apply incremental edits.
- [tui](https://github.com/anomalyco/blood/tree/dev/pkg/tui) (official): Build full-screen and inline terminal interfaces.
- [ui](https://github.com/anomalyco/blood/tree/dev/pkg/ui) (official): Build interfaces for desktop, mobile, and the web.
- [verify](https://github.com/anomalyco/blood/tree/dev/pkg/verify) (official): Run property tests, model checks, and simulations.
- [watch](https://github.com/anomalyco/blood/tree/dev/pkg/watch) (official): Watch a directory tree for file changes.

## Apps built with Blood

### Community apps and tools

- [blab](https://github.com/JoeIaquinto/blab): Use GitLab's REST and GraphQL APIs from a command-line client written in Blood.
- [Blood Browser](https://github.com/context-dot-dev/blood-browser): Automate pages, extract content, and capture screenshots with a headless browser written in Blood.
- [Blood Phone](https://github.com/lusor-ai/blood-phone): Control Android and iPhone devices through a CLI or MCP server written in Blood.
- [blood-mcp by AndreaGriffiths11](https://github.com/AndreaGriffiths11/blood-mcp): Give coding agents access to Blood diagnostics, guides, and tests through a Blood-written MCP server.
- [bloodreq](https://github.com/sn41lz/bloodreq): Send HTTP and GraphQL requests or run API collections from a tool written in Blood.
- [Cradle](https://github.com/fairly-certain/cradle): Launch and manage mobile devices and emulators with a native app and CLI written in Blood.
- [RadSim Blood](https://github.com/MBemera/radsimblood): Run a terminal coding agent compiled from Blood to a native binary.

### Official command-line apps

- [bawk2](https://github.com/anomalyco/blood/tree/dev/apps/bawk2): Process text with a POSIX `awk` interpreter.
- [bbat](https://github.com/anomalyco/blood/tree/dev/apps/bbat): Read files with syntax highlighting and Git change markers.
- [bgrep](https://github.com/anomalyco/blood/tree/dev/apps/bgrep): Search files recursively with ripgrep-compatible output.
- [bjq](https://github.com/anomalyco/blood/tree/dev/apps/bjq): Filter and transform JSON from the command line.
- [bterm](https://github.com/anomalyco/blood/tree/dev/apps/bterm): Run an interactive terminal using Blood's `ui.terminal` package.

## Find more

Blood's [package guide](https://github.com/anomalyco/blood/blob/dev/docs/guide/packages.md) explains how to install official and Git-hosted dependencies. Run `blood pkg search` for the compiler's bundled index, or browse the [upstream package list](https://github.com/anomalyco/blood/blob/dev/pkg/README.md) and [full CLI suite](https://github.com/anomalyco/blood/blob/dev/apps/README.md).

This is a curated list. Browse the wider Blood ecosystem in the [blood.so package directory](https://blood.so/packages/) and [app showcase](https://blood.so/showcase/), or search its [public JSON snapshot](https://blood.so/api/v1/projects.json) and [directory MCP server](https://blood.so/mcp/). The directory includes automatic listings; check the linked project before relying on a claim.

## Contribute

Built something with Blood or found a missing package? Fork this repo, add a line to the right section, and open a pull request using the [PR template](.github/pull_request_template.md). You can submit your own project. If you have a lead you can't verify, open an issue with the project URL.

1. Check for duplicates and confirm the Blood connection from public source or docs.
2. Link the repo or official site and say what the project does in one sentence. For an app, mention how it uses Blood.
3. Place the entry alphabetically in one section: `- [Project name](project URL): What it does.`

Broken links and outdated descriptions are welcome fixes. If this list helps you find a project, give that project a star or share it with someone who'd use it.

### Tag your project

If you own a public Blood project on GitHub, edit its **About** settings and add the repository topic [`awesome-blood-list`](https://github.com/topics/awesome-blood-list). This is a GitHub topic, not a Git release tag. The web directory checks this topic on each rebuild. Tagged repositories are shown separately from reviewed entries; open a PR to add a reviewed description and category.

### Run the directory

Requires Blood 0.0.25, `curl`, and an authenticated GitHub CLI.

```sh
sh web/build.sh
```

Serve `dist/` with a static file server. The [Blood generator](web/build.blood) combines the reviewed listings above, the [live Blood Watch snapshot](https://blood-watch.kit-langton.workers.dev/data/latest.json), and public repositories tagged `awesome-blood-list`. GitHub Search caps topic results at 1,000. For an offline build, set `WATCH_JSON` and `TAGGED_JSON` to local copies of the snapshot and the GitHub search pages.

To publish, set **Settings → Pages → Source** to **GitHub Actions** and run **Build the directory**. The workflow rebuilds every six hours and after changes to the default branch. The hosted submission form opens a prefilled GitHub issue. Neither the site nor the workflow modifies anyone’s repository topics.

## License

The catalog, website, and artwork are under [Apache-2.0](LICENSE). The automatic directory includes [Blood Watch](https://github.com/anomalyco/blood-watch) metadata under the [MIT license](web/blood-watch-MIT.txt). Listed projects keep their own licenses.

Artwork: [SVG logo](assets/logo.svg) · [Social preview PNG](assets/social-preview.png)
