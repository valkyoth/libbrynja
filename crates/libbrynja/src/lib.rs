//! Safe modern facade. This foundation has no cryptographic operations or C exports.
#![no_std]

use libbrynja_policy::Artifact;
pub use libbrynja_policy::OperationClass;

/// Product version, independent of the future C ABI version.
pub const PRODUCT_VERSION: &str = env!("CARGO_PKG_VERSION");

/// Filter proposals before operation-specific admission review.
///
/// ```
/// use libbrynja::{OperationClass, eligible_for_review};
/// assert!(!eligible_for_review(OperationClass::Legacy));
/// ```
#[must_use]
pub const fn eligible_for_review(class: OperationClass) -> bool {
    Artifact::Modern.accepts_class(class)
}

#[cfg(test)]
mod tests {
    use super::{OperationClass::*, eligible_for_review};

    #[test]
    fn only_modern_proposals_reach_review() {
        assert!(eligible_for_review(Modern));
        for other in [Legacy, RestrictedInterop, Research] {
            assert!(!eligible_for_review(other));
        }
    }
}
