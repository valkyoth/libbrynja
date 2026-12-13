//! Artifact separation, independent of OS, memory profile and backend evidence.
#![no_std]

/// Policy classification of a proposed operation.
#[derive(Clone, Copy, Debug, Eq, PartialEq)]
pub enum OperationClass {
    /// Candidate for new applications.
    Modern,
    /// Requires a separately approved protocol profile.
    RestrictedInterop,
    /// Historical data compatibility only.
    Legacy,
    /// No supported exports.
    Research,
}

/// A possible native distribution.
#[derive(Clone, Copy, Debug, Eq, PartialEq)]
pub enum Artifact {
    /// The main distribution.
    Modern,
    /// Optional, separately linked compatibility distribution.
    Legacy,
}

impl Artifact {
    /// Whether this artifact can consider the class for review.
    ///
    /// The result never grants an operation, backend or symbol admission.
    #[must_use]
    pub const fn accepts_class(self, class: OperationClass) -> bool {
        matches!(
            (self, class),
            (Self::Modern, OperationClass::Modern) | (Self::Legacy, OperationClass::Legacy)
        )
    }
}

#[cfg(test)]
mod tests {
    use super::{Artifact, OperationClass::*};

    #[test]
    fn distributions_are_disjoint() {
        for class in [Modern, RestrictedInterop, Legacy, Research] {
            assert_eq!(Artifact::Modern.accepts_class(class), class == Modern);
            assert_eq!(Artifact::Legacy.accepts_class(class), class == Legacy);
        }
    }
}
