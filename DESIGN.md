---
name: Awesome Blood
description: Searchable catalog for the Blood language ecosystem.
colors:
  ink: "#fff5f2"
  muted: "#d3b4c1"
  accent: "#ff91a1"
  accent-light: "#ffc1c6"
  surface: "#190e16"
  raised: "#261421"
  line: "#75465e"
typography:
  display:
    fontFamily: "system-ui, sans-serif"
    fontSize: "clamp(2.5rem, 7vw, 5.25rem)"
    lineHeight: 1.12
    letterSpacing: "-.04em"
  section:
    fontSize: "clamp(1.8rem, 4vw, 2.75rem)"
    lineHeight: 1.12
  subsection:
    fontSize: "1.2rem"
    lineHeight: 1.12
  introduction:
    fontSize: "1.125rem"
  body:
    fontFamily: "system-ui, sans-serif"
    fontSize: "1rem"
    lineHeight: 1.6
  metadata:
    fontSize: ".89rem"
rounded:
  control: ".4rem"
  code: ".2rem"
components:
  input:
    backgroundColor: "{colors.raised}"
    textColor: "{colors.ink}"
    rounded: "{rounded.control}"
    padding: ".55rem .7rem"
---

# Awesome Blood design

## Overview

Use the package-drop mark, plum background, and pink links from the original Awesome Blood artwork. Make the directory read like an inventory: names and sources line up so visitors can compare projects without opening each one.

## Colors

Use the ink tone for descriptions, muted text for repository owners and labels, and the accent for links and keyboard focus. Raised surfaces distinguish form controls. Fine rules separate results without boxing each one.

## Typography

Use system sans for both headings and controls. Reserve monospace for literal commands and topic names. Use tabular numerals in result counts.

## Layout

The directory is at most 69rem wide. Result rows have three columns: project, description, and listing details. At 44rem they stack, and search spans both filter columns. At 28rem the submission button moves below the input.

## Components

Use visible labels above fields. Keep listing origins explicit in text: Official, Reviewed, Tagged, or Indexed. Use the accent outline for keyboard focus throughout.
